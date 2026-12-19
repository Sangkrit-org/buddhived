# बुद्धिवेद · Buddhived

**एआई प्रोग्रामिङ्ग का सम्पूर्ण पाठ्यक्रम · Complete AI Programming**

यह पुस्तक *बुद्धिवेद* (हिन्दी, संस्करण 1.1) और उसके अंग्रेज़ी संस्करण *Buddhived* का साथी कोड-सङ्ग्रह है। पुस्तक किण्डल श्रृंखला "ॐ सांकृतम्" की है, लेखक राजेन्द्र कुमार पाण्डेय, प्रकाशक सांकृत ([sangkrit.org](https://sangkrit.org))।

This is the companion code for the book *Buddhived* (Hindi edition 1.1, and its English edition), from the Kindle series "Om Sangkritam" (ॐ सांकृतम्), by Rajendra Kumar Pandey, published by Sangkrit ([sangkrit.org](https://sangkrit.org)).

> घर में अभाव नहीं, बाहर का प्रभाव नहीं। · No lack within, no outside influence.
>
> कुछ भी अनावश्यक, कहीं नहीं! कभी नहीं! · Nothing unnecessary, nowhere, never.

## उपयोग · How to use

- **`hindi/`** में हिन्दी संस्करण का कोड है, **`english/`** में अंग्रेज़ी संस्करण का। हर अध्याय के फ़ोल्डर में पुस्तक के क्रम से `.py` फ़ाइलें, एक Colab नोटबुक, और एक README है जो बताता है कि कौन-सी फ़ाइल पुस्तक के किस खण्ड की है। अध्याय 18 में कोड नहीं है।
- **`hindi/`** holds the code of the Hindi edition and **`english/`** that of the English edition. Each chapter folder has the `.py` files in the book's order, a Colab notebook, and a README showing which file belongs to which section. Chapter 18 has no code.

**Colab (कुछ इंस्टॉल किए बिना · nothing to install):** नीचे की तालिका में किसी अध्याय का "खोलें / Open" दबाएँ। Ollama वाले अध्याय (7, 8, 9, 11, 14, 15, 17, 19, 20) अपने कम्प्यूटर पर बेहतर चलते हैं।

**अपने कम्प्यूटर पर · On your computer:**

```bash
git clone https://github.com/Sangkrit-org/buddhived.git
cd buddhived
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Ollama: [ollama.com](https://ollama.com) से इंस्टॉल करें, फिर `ollama pull qwen3:8b` और `ollama pull bge-m3`.

## अध्याय · Chapters

### हिन्दी

| अध्याय | Colab |
|---|---|
| [अध्याय 1: Python और प्रोग्रामर के औज़ार](hindi/ch01) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch01/ch01.ipynb) |
| [अध्याय 2: एआई का गणित](hindi/ch02) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch02/ch02.ipynb) |
| [अध्याय 3: डेटा के साथ काम](hindi/ch03) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch03/ch03.ipynb) |
| [अध्याय 4: पारम्परिक मशीन लर्निङ्ग](hindi/ch04) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch04/ch04.ipynb) |
| [अध्याय 5: डीप लर्निङ्ग (PyTorch)](hindi/ch05) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch05/ch05.ipynb) |
| [अध्याय 6: ट्रांसफ़ॉर्मर को भीतर से समझना](hindi/ch06) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch06/ch06.ipynb) |
| [अध्याय 7: भाषा मॉडल (LLM) का प्रयोग](hindi/ch07) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch07/ch07.ipynb) |
| [अध्याय 8: RAG — अपने दस्तावेज़ों से उत्तर](hindi/ch08) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch08/ch08.ipynb) |
| [अध्याय 9: एआई एजेण्ट](hindi/ch09) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch09/ch09.ipynb) |
| [अध्याय 10: मॉडल को अपने काम के अनुसार ढालना](hindi/ch10) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch10/ch10.ipynb) |
| [अध्याय 11: मल्टीमोडल और जनरेटिव एआई](hindi/ch11) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch11/ch11.ipynb) |
| [अध्याय 12: एआई को चलाना और सँभालना (MLOps)](hindi/ch12) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch12/ch12.ipynb) |
| [अध्याय 13: ज़िम्मेदार एआई, लाइसेंस और हिन्दी](hindi/ch13) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch13/ch13.ipynb) |
| [अध्याय 14: अपना निजी एआई सहायक: काम सौंपो, समय स्वतन्त्र करो](hindi/ch14) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch14/ch14.ipynb) |
| [अध्याय 15: Context engineering और एजेण्टों का orchestration](hindi/ch15) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch15/ch15.ipynb) |
| [अध्याय 16: Evals: एआई को परखने की विधि](hindi/ch16) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch16/ch16.ipynb) |
| [अध्याय 17: सोचने वाले मॉडल और RL से post-training](hindi/ch17) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch17/ch17.ipynb) |
| [अध्याय 19: अपने एआई शिक्षक की सृष्टि और मुक्ति](hindi/ch19) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch19/ch19.ipynb) |
| [अध्याय 20: सुरक्षित एआई: मुक्ति के बाद रक्षा](hindi/ch20) | [खोलें](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/hindi/ch20/ch20.ipynb) |

### English

| Chapter | Colab |
|---|---|
| [Chapter 1: Python and the Programmer’s Tools](english/ch01) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch01/ch01.ipynb) |
| [Chapter 2: The Mathematics of AI](english/ch02) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch02/ch02.ipynb) |
| [Chapter 3: Working with Data](english/ch03) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch03/ch03.ipynb) |
| [Chapter 4: Classical Machine Learning](english/ch04) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch04/ch04.ipynb) |
| [Chapter 5: Deep Learning (PyTorch)](english/ch05) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch05/ch05.ipynb) |
| [Chapter 6: Understanding the Transformer from the Inside](english/ch06) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch06/ch06.ipynb) |
| [Chapter 7: Using Language Models (LLMs)](english/ch07) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch07/ch07.ipynb) |
| [Chapter 8: RAG: Answers from Your Own Documents](english/ch08) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch08/ch08.ipynb) |
| [Chapter 9: AI Agents](english/ch09) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch09/ch09.ipynb) |
| [Chapter 10: Adapting a Model to Your Own Work](english/ch10) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch10/ch10.ipynb) |
| [Chapter 11: Multimodal and Generative AI](english/ch11) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch11/ch11.ipynb) |
| [Chapter 12: Running and Maintaining AI (MLOps)](english/ch12) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch12/ch12.ipynb) |
| [Chapter 13: Responsible AI, Licences and Indian Languages](english/ch13) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch13/ch13.ipynb) |
| [Chapter 14: Your Own Private AI Assistant: Hand Over Work, Free Your Time](english/ch14) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch14/ch14.ipynb) |
| [Chapter 15: Context Engineering and Agent Orchestration](english/ch15) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch15/ch15.ipynb) |
| [Chapter 16: Evals: The Method of Testing AI](english/ch16) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch16/ch16.ipynb) |
| [Chapter 17: Reasoning Models and Post-training with RL](english/ch17) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch17/ch17.ipynb) |
| [Chapter 19: The Creation and Liberation of Your AI Teacher](english/ch19) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch19/ch19.ipynb) |
| [Chapter 20: Secure AI: Protection after Liberation](english/ch20) | [Open](https://colab.research.google.com/github/Sangkrit-org/buddhived/blob/main/english/ch20/ch20.ipynb) |

## एआई शिक्षा प्रणाली ॐ · Part of Om

यह भण्डार एआई शिक्षा प्रणाली "ॐ सांकृतम्" का भाग है। ग्यारह पुस्तकों की पूरी श्रृंखला का केन्द्र एआई शिक्षक ॐ है : [Sangkrit-org/om](https://github.com/Sangkrit-org/om)। बुद्धिवेद का संचालक सूत्र है : **अपना एआई शिक्षक स्वयं बनाओ**।

This repository is part of the AI education system "Om Sangkritam"; the hub of the whole eleven-book series is the AI teacher Om: [Sangkrit-org/om](https://github.com/Sangkrit-org/om).

## लाइसेंस · Licences

| भाग · Part | लाइसेंस · Licence |
|---|---|
| अध्याय 1–17 का कोड · Code of Chapters 1–17 | [MIT](LICENSE) |
| ॐ का कोड: अध्याय 19–20 · Om's code: Chapters 19–20 | [AGPL-3.0-or-later](LICENSES/AGPL-3.0-or-later.txt) |
| ॐ का ज्ञान-आधार, अर्पण का डेटा और संविधान (`.jsonl`, `samvidhan.md`, `constitution.md`) · Om's knowledge base, offering data and constitution | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| पुस्तक का पाठ · The text of the book | © 2026 राजेन्द्र कुमार पाण्डेय · Rajendra Kumar Pandey. सर्वाधिकार सुरक्षित, केवल किण्डल पर (DRM) · All rights reserved; Kindle only (DRM). |

हर फ़ाइल के आरम्भ में `SPDX-License-Identifier` उसका लाइसेंस बताता है। नामों के उपयोग के लिए [नाम-नीति · Name policy](NAME-POLICY.md) और योगदान के लिए [CONTRIBUTING.md](CONTRIBUTING.md) देखें।

The `SPDX-License-Identifier` at the top of each file gives its licence. See the [Name policy](NAME-POLICY.md) for the use of names, and [CONTRIBUTING.md](CONTRIBUTING.md) for contributions.

## सम्पर्क · Contact

system@sangkrit.net · [sangkrit.org](https://sangkrit.org)

ॐ सांकृतम्!
