# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 17, 17.5 GRPO: छोटे मॉडल को सोचना सिखाना
# https://github.com/Sangkrit-org/buddhived

from datasets import Dataset
from trl import GRPOConfig, GRPOTrainer

NIYAM = "प्रश्न हल करो। पहले <soch> में सोचो, फिर <uttar> में केवल अन्तिम सङ्ख्या लिखो।"
prashn = [("3 किलो चावल 52 रुपये किलो, कुल कितने रुपये?", 156),
          ("500 में से 376 घटाओ।", 124)]                 # … असली प्रयोग में हज़ारों
data = Dataset.from_list([{"prompt": [{"role": "system", "content": NIYAM},
                                      {"role": "user", "content": p}], "sahi": s}
                          for p, s in prashn])

trainer = GRPOTrainer(
    model="Qwen/Qwen3-0.6B",
    reward_funcs=[sahi_uttar_puraskar, dhaancha_puraskar],     # 17.3
    args=GRPOConfig(output_dir="grpo-ganit", num_generations=8,
                    max_completion_length=256, learning_rate=1e-6),
    train_dataset=data)
trainer.train()
