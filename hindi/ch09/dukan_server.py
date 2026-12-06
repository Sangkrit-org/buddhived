# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 9, 9.5 MCP: उपकरणों का साझा प्लग
# https://github.com/Sangkrit-org/buddhived

# dukan_server.py — दुकान के उपकरणों का MCP सर्वर
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("dukan")
BHAV = {"चीनी": 45, "दाल": 120, "चावल": 60}


@mcp.tool()
def bhav_batao(vastu: str) -> str:
    """किसी वस्तु का आज का भाव (रुपये प्रति किलो) बताता है।"""
    return f"{vastu}: {BHAV[vastu]} रुपये/किलो" if vastu in BHAV else f"{vastu} का भाव नहीं मिला"


@mcp.tool()
def bill_banao(vastu: str, kilo: float) -> str:
    """किसी वस्तु की दी गई मात्रा का बिल बनाता है।"""
    if vastu not in BHAV:
        return f"{vastu} का भाव नहीं मिला"
    return f"{vastu} {kilo} किलो × {BHAV[vastu]} = {kilo * BHAV[vastu]:.0f} रुपये"


if __name__ == "__main__":
    mcp.run()          # stdio पर चलता है; MCP-समर्थ ऐप इसे स्वयं शुरू करते हैं
