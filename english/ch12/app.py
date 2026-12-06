# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 12, 12.2 FastAPI: turning a model into an API
# https://github.com/Sangkrit-org/buddhived

# app.py: the spam model of Chapter 4 as a web service
import logging
import os
import time

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
KEY = os.environ.get("SERVICE_KEY", "change-me")

messages = ["congratulations you won a prize click now", "open this link for a free recharge",
            "your account will close send the otp", "bring milk in the evening",
            "meeting tomorrow morning", "paid the electricity bill"]
model = make_pipeline(TfidfVectorizer(), MultinomialNB())
model.fit(messages, [1, 1, 1, 0, 0, 0])

app = FastAPI(title="Spam check service")


class Query(BaseModel):
    text: str


class Result(BaseModel):
    spam: bool
    confidence: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/check", response_model=Result)
def check(q: Query, x_key: str = Header(default="")):
    if x_key != KEY:
        raise HTTPException(status_code=401, detail="wrong key")
    if not q.text.strip():
        raise HTTPException(status_code=422, detail="text is empty")
    start = time.perf_counter()
    prob = float(model.predict_proba([q.text])[0][1])
    logging.info("check length=%d spam=%.2f time_ms=%.1f",
                 len(q.text), prob, (time.perf_counter() - start) * 1000)
    return Result(spam=prob >= 0.5, confidence=round(prob, 3))


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    c = TestClient(app)
    print(c.get("/health").json())
    print(c.post("/check", json={"text": "click now for a prize"}, headers={"x-key": KEY}).json())
    print(c.post("/check", json={"text": "hello"}).status_code)          # 401
