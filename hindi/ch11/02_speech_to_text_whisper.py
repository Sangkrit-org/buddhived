# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 11, 11.3 बोली से पाठ (Whisper)
# https://github.com/Sangkrit-org/buddhived

from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")   # पहली बार मॉडल उतरता है
khand, jankari = model.transcribe("sandesh.wav", language="hi")
print("भाषा:", jankari.language)
print(" ".join(k.text for k in khand))
