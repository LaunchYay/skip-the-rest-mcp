from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from api import SkipTheRestError, ask, cost_lines, people


class FindSoftware(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        try:
            found = ask("find", words=tool_parameters.get("words"), people=people(tool_parameters.get("people")))
        except SkipTheRestError as error:
            yield self.create_text_message(str(error))
            return
        first = found.get("first") or []
        lines = [f"For {found['for']}:"] if first and found.get("for") else []
        for one in first:
            name = one.get("name") or one.get("tool") or "A tool"
            lines += cost_lines(name, one.get("costs"))
            if one.get("is"):
                lines.append(f"  {one['is']}")
            if one.get("page"):
                lines.append(f"  more: {one['page']}")
        if not first:
            kinds = ", ".join(k["name"] for k in found.get("kinds") or [] if k.get("name"))
            lines.append("Nothing fits those words. Name the kind of software"
                         + (f". Skip The Rest compares: {kinds}." if kinds else ", such as invoicing or time tracking."))
        yield self.create_text_message("\n".join(lines))
        yield self.create_json_message(found)
