# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 9, 9.10 कम्प्यूटर और ब्राउज़र चलाने वाले एजेण्ट
# https://github.com/Sangkrit-org/buddhived

from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

ANUMAT = {"sangkrit.org", "ncert.nic.in"}          # केवल ये साइटें


def prishth_padho(url: str) -> str:
    """किसी अनुमत वेब-पृष्ठ का दिखने वाला पाठ लौटाता है (केवल पढ़ना)।"""
    host = urlparse(url).hostname or ""
    if not any(host == s or host.endswith("." + s) for s in ANUMAT):
        return f"अनुमति नहीं: {host}"
    with sync_playwright() as p:
        b = p.chromium.launch()                    # अलग, ख़ाली प्रोफ़ाइल: कोई लॉग-इन नहीं
        pg = b.new_page()
        pg.goto(url, timeout=20000)
        paath = pg.inner_text("body")
        b.close()
    return "<bahari_paath>\n" + paath[:4000] + "\n</bahari_paath>"
