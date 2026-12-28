from typing import Any

from dify_plugin import ToolProvider


class SkipTheRestProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """The API is public: there is no key to check."""
