# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 10, 10.4 असली मॉडल को ढालना (Hugging Face + PEFT)
# https://github.com/Sangkrit-org/buddhived

from datasets import load_dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

MODEL = "Qwen/Qwen2.5-0.5B-Instruct"        # छोटा खुला मॉडल; लाइसेंस पहले पढ़ो
data = load_dataset("json", data_files={"train": "train.jsonl", "test": "test.jsonl"})

lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                  target_modules=["q_proj", "k_proj", "v_proj", "o_proj"], task_type="CAUSAL_LM")
trainer = SFTTrainer(
    model=MODEL,
    train_dataset=data["train"],
    eval_dataset=data["test"],
    peft_config=lora,
    args=SFTConfig(output_dir="saar-lora", num_train_epochs=3, per_device_train_batch_size=4,
                   learning_rate=2e-4, logging_steps=10, eval_strategy="epoch"),
)
trainer.train()
trainer.save_model("saar-lora")                 # केवल LoRA जोड़ सहेजता है (कुछ MB)
