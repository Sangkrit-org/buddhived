# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 16, 16.4 Checking with a model (LLM-as-judge)
# https://github.com/Sangkrit-org/buddhived

JUDGE = "qwen3:14b"       # the examiner model; better if larger than the one answering

RUBRIC = """You are a strict examiner. Check the answer on these three criteria:
1. Faithfulness: every fact is supported by the given context.
2. Completeness: every part of the question is answered.
3. Language: simple, correct English.
First write a one-line reason for each criterion, then at the end only this JSON:
{"faithful": 0 or 1, "complete": 0 or 1, "language": 0 or 1}"""


def judge(question: str, context: str, answer: str) -> dict:
    r = ollama.chat(model=JUDGE, think=False, messages=[
        {"role": "system", "content": RUBRIC},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:\n{answer}"}])
    text = r.message.content
    return json.loads(text[text.rfind("{"):])


def agreement(mine: list[int], judges: list[int]) -> float:
    """How far my decisions and the examiner's agree."""
    return sum(a == b for a, b in zip(mine, judges)) / len(mine)
