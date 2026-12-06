# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 17, 17.5 GRPO: teaching a small model to reason
# https://github.com/Sangkrit-org/buddhived

from datasets import Dataset
from trl import GRPOConfig, GRPOTrainer

RULES = "Solve the problem. First reason inside <reasoning>, then write only the final number inside <answer>."
problems = [("3 kg of rice at 52 rupees a kg; how many rupees in all?", 156),
            ("Subtract 376 from 500.", 124)]                 # … thousands in a real experiment
data = Dataset.from_list([{"prompt": [{"role": "system", "content": RULES},
                                      {"role": "user", "content": p}], "target": t}
                          for p, t in problems])

trainer = GRPOTrainer(
    model="Qwen/Qwen3-0.6B",
    reward_funcs=[correct_answer_reward, format_reward],     # 17.3
    args=GRPOConfig(output_dir="grpo-maths", num_generations=8,
                    max_completion_length=256, learning_rate=1e-6),
    train_dataset=data)
trainer.train()
