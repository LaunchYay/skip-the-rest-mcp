"""A stand-in for a model, so that the examples can run whole without a key.

python stand_in.py FILE : copies FILE alone into an empty folder and starts it as its reader would, with
MODEL and a key filled in. The stand-in calls the cost tool once, then repeats what the tool gave back."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

NAME = "stand-in"
ASK = {"tool": "acuity-scheduling", "people": 20}
asked = []


def cost_tool(body):
    return next(n for n in re.findall(r'"name": ?"([a-z_]+)"', json.dumps(body["tools"])) if "cost" in n)


def chat(b):
    got = [m["content"] for m in b["messages"] if m["role"] == "tool"]
    m = {"role": "assistant", "content": f"The tool said: {got[-1]}"} if got else {
        "role": "assistant", "content": None, "tool_calls": [
            {"id": "c1", "type": "function", "function": {"name": cost_tool(b), "arguments": json.dumps(ASK)}}]}
    return {"id": "1", "object": "chat.completion", "created": 1, "model": NAME, "choices": [
        {"index": 0, "message": m, "finish_reason": "stop" if got else "tool_calls"}],
        "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}}


def responses(b):
    got = [i["output"] for i in b["input"] if isinstance(i, dict) and i.get("type") == "function_call_output"]
    out = {"type": "message", "id": "m1", "role": "assistant", "status": "completed", "content": [
        {"type": "output_text", "text": f"The tool said: {got[-1]}", "annotations": []}]} if got else {
        "type": "function_call", "id": "f1", "call_id": "c1", "status": "completed", "name": cost_tool(b), "arguments": json.dumps(ASK)}
    return {"id": "r1", "object": "response", "created_at": 1, "model": NAME, "status": "completed", "output": [out],
            "parallel_tool_calls": False, "tool_choice": "auto", "tools": [],
            "usage": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2,
                      "input_tokens_details": {"cached_tokens": 0}, "output_tokens_details": {"reasoning_tokens": 0}}}


def generate(b):
    got = [p for c in b["contents"] for p in c["parts"] if "functionResponse" in p]
    part = {"text": f"The tool said: {json.dumps(got[-1])}"} if got else {"functionCall": {"name": cost_tool(b), "args": ASK}}
    return {"candidates": [{"content": {"role": "model", "parts": [part]}, "finishReason": "STOP", "index": 0}],
            "usageMetadata": {"promptTokenCount": 1, "candidatesTokenCount": 1, "totalTokenCount": 2}}


class Model(BaseHTTPRequestHandler):
    def do_POST(self):
        b = json.loads(self.rfile.read(int(self.headers["content-length"])))
        kind = chat if self.path.endswith("/chat/completions") else responses if self.path.endswith("/responses") else generate
        asked.append(b.get("model") or self.path)
        answer, how = json.dumps(kind(b)), "application/json"
        if "alt=sse" in self.path:
            answer, how = f"data: {answer}\n\n", "text/event-stream"
        self.send_response(200)
        self.send_header("content-type", how)
        self.send_header("content-length", str(len(answer.encode())))
        self.end_headers()
        self.wfile.write(answer.encode())

    def log_message(self, *args):
        pass


def main(file):
    web = ThreadingHTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=web.serve_forever, daemon=True).start()
    here = f"http://127.0.0.1:{web.server_port}"
    text = Path(file).read_text()
    adk = "root_agent" in text
    env = {**os.environ, "MODEL": f"gemini-{NAME}" if adk else NAME if re.search("OpenAIChat(Client|Generator)", text) else f"openai:{NAME}",
           "OPENAI_API_KEY": "none", "OPENAI_BASE_URL": f"{here}/v1",
           "GOOGLE_API_KEY": "none", "GOOGLE_GEMINI_BASE_URL": here}
    with tempfile.TemporaryDirectory() as empty:
        if adk:
            Path(empty, "software_finder").mkdir()
            shutil.copy(file, Path(empty, "software_finder", "agent.py"))
            start = [str(Path(sys.executable).with_name("adk")), "run", "software_finder", "What does Acuity Scheduling cost for 20 people?"]
        else:
            shutil.copy(file, Path(empty, "new_file.py"))
            start = [sys.executable, "new_file.py"]
        r = subprocess.run(start, cwd=empty, env=env, capture_output=True, text=True, timeout=180)
    print(r.stdout[-900:], r.stderr[-3000:] if r.returncode else "")
    print("the model was asked as:", asked)
    assert r.returncode == 0 and "Acuity Scheduling" in r.stdout and "seen" in r.stdout
    assert len(asked) == 2 and all(NAME in a for a in asked)
    print("OK", file)


main(sys.argv[1])
