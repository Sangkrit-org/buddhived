# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 20, 20.6 आपूर्ति-शृंखला: मॉडल, पैकेज और सर्वर
# https://github.com/Sangkrit-org/buddhived

import hashlib


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for tukda in iter(lambda: f.read(1 << 20), b""):
            h.update(tukda)
    return h.hexdigest()


APEKSHIT = "..."        # मॉडल के आधिकारिक पृष्ठ पर दिया हैश
assert sha256("model.gguf") == APEKSHIT, "फ़ाइल बदली हुई है: मत चलाओ!"
