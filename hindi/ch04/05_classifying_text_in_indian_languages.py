# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 4, 4.7 हिन्दी पाठ का वर्गीकरण
# https://github.com/Sangkrit-org/buddhived

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

sandesh = ["बधाई हो आपने दस लाख का इनाम जीता अभी क्लिक करें",
           "मुफ्त रिचार्ज पाने के लिए यह लिङ्क खोलें",
           "आपका खाता बन्द होगा तुरन्त ओटीपी भेजें",
           "सस्ता लोन बिना कागज के अभी कॉल करें",
           "शाम को दूध लेते आना", "कल सुबह दस बजे बैठक है",
           "माँ ने खाने पर बुलाया है", "बिजली का बिल जमा कर दिया"]
label = [1, 1, 1, 1, 0, 0, 0, 0]

model = make_pipeline(TfidfVectorizer(token_pattern=r"[^\s]+"), MultinomialNB())
model.fit(sandesh, label)
for s in ["अभी क्लिक करें और इनाम पाएँ", "कल बाज़ार चलेंगे"]:
    print(s, "->", "स्पैम" if model.predict([s])[0] else "सामान्य")
