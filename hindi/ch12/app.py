# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 12, 12.2 FastAPI: मॉडल को API बनाना
# https://github.com/Sangkrit-org/buddhived

# app.py — अध्याय 4 का स्पैम-मॉडल एक वेब-सेवा के रूप में
import logging
import os
import time

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
KUNJI = os.environ.get("SEVA_KUNJI", "badlo-mujhe")

sandesh = ["बधाई हो इनाम जीता अभी क्लिक करें", "मुफ्त रिचार्ज के लिए लिङ्क खोलें",
           "खाता बन्द होगा ओटीपी भेजें", "शाम को दूध लेते आना", "कल सुबह बैठक है",
           "बिजली का बिल जमा कर दिया"]
model = make_pipeline(TfidfVectorizer(token_pattern=r"[^\s]+"), MultinomialNB())
model.fit(sandesh, [1, 1, 1, 0, 0, 0])

app = FastAPI(title="स्पैम-जाँच सेवा")


class Prashn(BaseModel):
    paath: str


class Uttar(BaseModel):
    spam: bool
    vishwas: float


@app.get("/swasthya")
def swasthya():
    return {"sthiti": "ठीक"}


@app.post("/janch", response_model=Uttar)
def janch(p: Prashn, x_kunji: str = Header(default="")):
    if x_kunji != KUNJI:
        raise HTTPException(status_code=401, detail="कुञ्जी ग़लत है")
    if not p.paath.strip():
        raise HTTPException(status_code=422, detail="पाठ खाली है")
    shuru = time.perf_counter()
    prob = float(model.predict_proba([p.paath])[0][1])
    logging.info("janch lambai=%d spam=%.2f samay_ms=%.1f",
                 len(p.paath), prob, (time.perf_counter() - shuru) * 1000)
    return Uttar(spam=prob >= 0.5, vishwas=round(prob, 3))


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    c = TestClient(app)
    print(c.get("/swasthya").json())
    print(c.post("/janch", json={"paath": "अभी क्लिक करें इनाम"}, headers={"x-kunji": KUNJI}).json())
    print(c.post("/janch", json={"paath": "नमस्ते"}).status_code)          # 401
