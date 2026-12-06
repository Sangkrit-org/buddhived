# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1
# कमाण्ड (टर्मिनल में चलाएँ)

# --- 1.1 तैयारी ---
mkdir ai_pustak && cd ai_pustak
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# --- 1.8 Git: हर बदलाव का इतिहास ---
git init
git add kharch.py
git commit -m "खर्च-पञ्जी का पहला रूप"
# बदलाव के बाद
git diff
git commit -am "रकम की जाँच जोड़ी"
git log --oneline
