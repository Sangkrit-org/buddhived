# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 13, 13.5 हिन्दी में एआई की चुनौतियाँ
# https://github.com/Sangkrit-org/buddhived

import unicodedata

a = "\u0958\u0932\u092e"      # क़लम: 'क़' एक ही अक्षर (U+0958)
b = "\u0915\u093c\u0932\u092e"  # क़लम: 'क' + नुक्ता, दो अक्षर
print(a == b, len(a), len(b))            # आँख को एक, कम्प्यूटर को अलग
print(unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b))   # एक रूप में लाने पर बराबर
