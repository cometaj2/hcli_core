from typing import Any, Mapping, Optional, Union
import io


class CLIExecutionResult:
    """
    Optional wrapper returned by CLI.execute().
    Connectors that understand it apply the declared
    Content-Type and headers; everything else is ignored
    and the legacy octet-stream path is used.
    """
    def __init__(
        self,
        stream: Union[io.BytesIO, bytes, Any],  # generator, BytesIO, bytes, None
        content_type: Optional[str] = None,
        headers: Optional[Mapping[str, str]] = None,
        status: Optional[int] = None,
    ):
        self.stream = stream
        self.content_type = content_type or "application/octet-stream"
        self.headers = dict(headers or {})
        self.status = status
