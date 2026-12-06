# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, 9.5 MCP: a shared plug for tools
# https://github.com/Sangkrit-org/buddhived

# shop_server.py: an MCP server for the shop's tools
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("shop")
PRICES = {"sugar": 45, "dal": 120, "rice": 60}


@mcp.tool()
def get_price(item: str) -> str:
    """Gives today's price of an item (rupees per kg)."""
    return f"{item}: {PRICES[item]} rupees/kg" if item in PRICES else f"No price found for {item}"


@mcp.tool()
def make_bill(item: str, kg: float) -> str:
    """Makes the bill for a given quantity of an item."""
    if item not in PRICES:
        return f"No price found for {item}"
    return f"{item} {kg} kg × {PRICES[item]} = {kg * PRICES[item]:.0f} rupees"


if __name__ == "__main__":
    mcp.run()          # runs over stdio; MCP-capable apps start it themselves
