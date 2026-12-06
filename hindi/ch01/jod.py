# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.12 टर्मिनल: प्रोग्रामर की कार्यशाला
# https://github.com/Sangkrit-org/buddhived

# jod.py — टर्मिनल से चलाओ:  python jod.py 12 30 8
import os
import sys

sankhyaen = [float(x) for x in sys.argv[1:]]
print("योग:", sum(sankhyaen))

# कुञ्जी पहले टर्मिनल में रखो:  export MERI_KUNJI=...   (Windows: $env:MERI_KUNJI="...")
kunji = os.environ.get("MERI_KUNJI")
print("कुञ्जी मिली" if kunji else "कुञ्जी नहीं मिली")
