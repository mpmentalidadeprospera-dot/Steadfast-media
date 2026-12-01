"""Error kinds the publisher understands.

transient  -> try again on a later run (counts as an attempt)
permanent  -> this post will not work as it is; stop and open an issue
auth       -> the token or the permissions are wrong; nothing will work until
              someone fixes the setup, so it never burns the post's attempts
"""

from __future__ import annotations


class EngineError(Exception):
    kind = "permanent"

    def __init__(self, message: str, *, detail: str | None = None):
        super().__init__(message)
        self.detail = detail


class TransientError(EngineError):
    kind = "transient"


class PermanentError(EngineError):
    kind = "permanent"


class AuthError(EngineError):
    kind = "auth"


class StillProcessing(Exception):
    """Instagram has not finished processing the video yet; check next run."""
