# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 16, 16.7 परख को निरन्तर चलाओ
# https://github.com/Sangkrit-org/buddhived

import csv
from datetime import date


def darj_karo(parinaam: dict, model: str, file="ank_itihas.csv"):
    with open(file, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([date.today().isoformat(), model,
                                round(parinaam["ausat"], 3), round(parinaam["sada_sahi"], 3)])


def girawat_rok(naya: float, purana: float, chhoot: float = 0.02):
    assert naya >= purana - chhoot, f"अङ्क गिरे: {purana:.2f} से {naya:.2f}। बदलाव रोको!"
