# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 4, 4.7 Classifying text in Indian languages
# https://github.com/Sangkrit-org/buddhived

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

messages = ["बधाई हो आपने दस लाख का इनाम जीता अभी क्लिक करें",   # you won a prize, click now
            "मुफ्त रिचार्ज पाने के लिए यह लिङ्क खोलें",          # open this link for a free recharge
            "आपका खाता बन्द होगा तुरन्त ओटीपी भेजें",            # your account will close, send the OTP
            "सस्ता लोन बिना कागज के अभी कॉल करें",               # cheap loan without papers, call now
            "शाम को दूध लेते आना",                              # bring milk in the evening
            "कल सुबह दस बजे बैठक है",                            # meeting tomorrow at ten
            "माँ ने खाने पर बुलाया है",                          # mother has invited us to eat
            "बिजली का बिल जमा कर दिया"]                         # paid the electricity bill
labels = [1, 1, 1, 1, 0, 0, 0, 0]

model = make_pipeline(TfidfVectorizer(token_pattern=r"[^\s]+"), MultinomialNB())
model.fit(messages, labels)
for s in ["अभी क्लिक करें और इनाम पाएँ", "कल बाज़ार चलेंगे"]:
    print(s, "->", "spam" if model.predict([s])[0] else "normal")
