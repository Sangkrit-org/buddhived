# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 12, 12.3 Streamlit: बिना वेब-ज्ञान के इण्टरफ़ेस
# https://github.com/Sangkrit-org/buddhived

# ui.py — चलाओ: streamlit run ui.py
import requests
import streamlit as st

st.title("स्पैम-जाँच")
paath = st.text_area("सन्देश यहाँ चिपकाओ")
if st.button("जाँचो") and paath.strip():
    r = requests.post("http://127.0.0.1:8000/janch", json={"paath": paath},
                      headers={"x-kunji": st.secrets.get("kunji", "")}, timeout=10).json()
    st.metric("स्पैम की सम्भावना", f"{r['vishwas'] * 100:.0f}%")
    st.write("स्पैम लगता है" if r["spam"] else "सामान्य लगता है")
