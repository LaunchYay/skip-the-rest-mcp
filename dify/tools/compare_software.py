from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from api import SkipTheRestError, ask, cost_lines, people


class CompareSoftware(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        names = [n.strip() for n in str(tool_parameters.get("tools") or "").split(",") if n.strip()]
        if not 2 <= len(names) <= 4:
            yield self.create_text_message("Give two to four names, separated by commas.")
            return
        try:
            found = ask("compare", tools=names, people=people(tool_parameters.get("people")))
        except SkipTheRestError as error:
            yield self.create_text_message(str(error))
            return
        lines = []
        for one in found.get("tools") or []:
            lines += cost_lines(one.get("name") or one.get("tool") or "A tool", one.get("costs"))
        if found.get("page"):
            lines.append(f"Beside each other: {found['page']}")
        yield self.create_text_message("\n".join(lines))
        yield self.create_json_message(found)
