# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 13, 13.5 The challenges of AI in Indian languages
# https://github.com/Sangkrit-org/buddhived

import unicodedata

a = "क़लम"      # क़लम (pen): 'क़' as a single character (U+0958)
b = "क़लम"  # क़लम: 'क' + nukta, two characters
print(a == b, len(a), len(b))            # one to the eye, different to the computer
print(unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b))   # equal once brought to one form
