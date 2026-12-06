# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 9, 9.7 काम सौंपो: स्वचालित दैनिक काम
# https://github.com/Sangkrit-org/buddhived

# dainik_saar.py
from datetime import date
import ollama
from sahayak import GHAR, kaam_suchi          # 9.2 वाले फ़ङ्क्शन sahayak.py में रखो

aaj = date.today().isoformat()
prashn = (f"आज {aaj} है। नीचे बाकी काम हैं। आज-कल के ज़रूरी काम सबसे ऊपर, "
          f"बीती तिथि वाले 'देर' लिखकर, और अन्त में एक छोटा सुझाव दो।\n\n{kaam_suchi()}")
r = ollama.chat(model="qwen3:8b", messages=[{"role": "user", "content": prashn}], think=False)
(GHAR / f"dainik_{aaj}.md").write_text(r.message.content, encoding="utf-8")
