# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 11, 11.3 Speech to text (Whisper)
# https://github.com/Sangkrit-org/buddhived

from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")   # the model downloads the first time
segments, info = model.transcribe("message.wav")                    # or language="hi", "en", "ta"…
print("language:", info.language)
print(" ".join(s.text for s in segments))
