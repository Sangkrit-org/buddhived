# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 17, 17.4 DPO: training from preference
# https://github.com/Sangkrit-org/buddhived

from datasets import Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer
from trl import DPOConfig, DPOTrainer

NAME = "Qwen/Qwen3-0.6B"
model = AutoModelForCausalLM.from_pretrained(NAME)
tok = AutoTokenizer.from_pretrained(NAME)

data = Dataset.from_list([
    {"prompt": [{"role": "user", "content": "Write a message reminding a customer of their credit."}],
     "chosen": [{"role": "assistant", "content":
                 "Namaste, I hope you are well. 450 rupees are outstanding in your account; "
                 "please settle it at your convenience. Thank you!"}],
     "rejected": [{"role": "assistant", "content": "You owe 450 rupees. Pay at once."}]},
    # … in a real experiment at least a few hundred pairs
])

trainer = DPOTrainer(model=model,
                     args=DPOConfig(output_dir="dpo-polite", beta=0.1, num_train_epochs=1,
                                    per_device_train_batch_size=2),
                     train_dataset=data, processing_class=tok)
trainer.train()
