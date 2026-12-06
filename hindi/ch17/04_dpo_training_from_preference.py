# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 17, 17.4 DPO: पसन्द से सिखाना
# https://github.com/Sangkrit-org/buddhived

from datasets import Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import DPOConfig, DPOTrainer

NAAM = "Qwen/Qwen3-0.6B"
model = AutoModelForCausalLM.from_pretrained(NAAM)
tok = AutoTokenizer.from_pretrained(NAAM)

data = Dataset.from_list([
    {"prompt": [{"role": "user", "content": "ग्राहक को उधार याद दिलाने का सन्देश लिखो।"}],
     "chosen": [{"role": "assistant", "content":
                 "नमस्ते जी, आशा है आप कुशल हैं। आपके खाते में 450 रुपये बाकी हैं; "
                 "सुविधा अनुसार चुका दीजिएगा। धन्यवाद!"}],
     "rejected": [{"role": "assistant", "content": "तुम्हारे 450 रुपये बाकी हैं। तुरन्त भरो।"}]},
    # … असली प्रयोग में कम से कम कुछ सौ जोड़ियाँ
])

trainer = DPOTrainer(model=model,
                     args=DPOConfig(output_dir="dpo-vinamra", beta=0.1, num_train_epochs=1,
                                    per_device_train_batch_size=2),
                     train_dataset=data, processing_class=tok)
trainer.train()
