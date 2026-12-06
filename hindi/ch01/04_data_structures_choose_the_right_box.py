# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.10 डेटा-संरचनाएँ: सही डिब्बा चुनो
# https://github.com/Sangkrit-org/buddhived

from collections import deque

grahak = ["रमा", "सुनील", "रमा", "आयशा"]
anokhe = set(grahak)                   # {'रमा', 'सुनील', 'आयशा'}
print("रमा" in anokhe)                 # set में खोज तुरन्त होती है

bhav = {"चावल": 52, "दाल": 110}         # नाम से सीधी पहुँच
print(bhav["दाल"])

qatar = deque(["पहला", "दूसरा"])        # दुकान की कतार
qatar.append("तीसरा")                   # पीछे जुड़ो
print(qatar.popleft())                  # आगे से निकलो: पहला
