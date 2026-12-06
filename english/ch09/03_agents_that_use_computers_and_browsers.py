# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, 9.10 Agents that use computers and browsers
# https://github.com/Sangkrit-org/buddhived

from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ALLOWED = {"sangkrit.org", "ncert.nic.in"}          # only these sites


def read_page(url: str) -> str:
    """Returns the visible text of an allowed web page (reading only)."""
    host = urlparse(url).hostname or ""
    if not any(host == s or host.endswith("." + s) for s in ALLOWED):
        return f"Not allowed: {host}"
    with sync_playwright() as p:
        b = p.chromium.launch()                    # a separate, empty profile: no logins
        pg = b.new_page()
        pg.goto(url, timeout=20000)
        text = pg.inner_text("body")
        b.close()
    return "<external_text>\n" + text[:4000] + "\n</external_text>"
