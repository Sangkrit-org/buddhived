# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.9 टेस्ट: कोड पर भरोसा
# https://github.com/Sangkrit-org/buddhived

import pytest
from khata import Khata


def test_jama_aur_nikaalo():
    k = Khata("राम")
    k.jama(100)
    k.nikaalo(40)
    assert k.shesh == 60


def test_zyada_nikaalna_mana():
    k = Khata("राम")
    with pytest.raises(ValueError):
        k.nikaalo(10)
