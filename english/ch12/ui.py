# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 12, 12.3 Streamlit: an interface without web knowledge
# https://github.com/Sangkrit-org/buddhived

# ui.py: run with  streamlit run ui.py
import requests
import streamlit as st

st.title("Spam check")
text = st.text_area("Paste the message here")
if st.button("Check") and text.strip():
    r = requests.post("http://127.0.0.1:8000/check", json={"text": text},
                      headers={"x-key": st.secrets.get("key", "")}, timeout=10).json()
    st.metric("Chance of spam", f"{r['confidence'] * 100:.0f}%")
    st.write("Looks like spam" if r["spam"] else "Looks normal")
