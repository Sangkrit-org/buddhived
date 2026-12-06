# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 15, 15.4 Tool results and the context of tools
# https://github.com/Sangkrit-org/buddhived

def shorten(result: str, limit: int = 1500) -> str:
    """Shorten a large tool result before putting it into the context."""
    if len(result) <= limit:
        return result
    rest = len(result) - limit
    return (result[:limit] + f"\n… ({rest} more characters; for the next part, "
            "call the same tool again with start=" + str(limit) + ")")
