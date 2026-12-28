from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from api import SkipTheRestError, ask, cost_lines, people


class SoftwareCost(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            found = ask("cost", tool=tool_parameters.get("tool"), people=people(tool_parameters.get("people")))
        except SkipTheRestError as error:
            yield self.create_text_message(str(error))
            return
        lines = cost_lines(found.get("name") or found.get("tool") or "This tool", found.get("costs"))
        if found.get("for"):
            lines.insert(0, f"For {found['for']}:")
        if found.get("page"):
            lines.append(f"More: {found['page']}")
        yield self.create_text_message("\n".join(lines))
        yield self.create_json_message(found)
