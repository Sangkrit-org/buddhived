# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 2, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import numpy as np

mahina = np.arange(1, 7)                                # जून से नवम्बर
bill = np.array([1980, 2150, 2010, 1720, 1480, 1350])   # रुपये

# सीधी रेखा: bill = w * mahina + b  (NumPy का बना-बनाया least squares)
w, b = np.polyfit(mahina, bill, 1)
print(f"ढलान w = {w:.0f} रुपये प्रति महीना, b = {b:.0f}")
print("दिसम्बर (7) का अनुमान:", round(w * 7 + b), "रुपये")

galti = bill - (w * mahina + b)
print("औसत भूल:", round(np.abs(galti).mean()), "रुपये")
