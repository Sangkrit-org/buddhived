# Buddhived (बुद्धिवेद): AI Programming: Chapter 1
# Commands (run in the terminal)

# --- 1.1 Getting ready ---
mkdir ai_book && cd ai_book
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# --- 1.8 Git: a history of every change ---
git init
git add expenses.py
git commit -m "First version of the expense register"
# after a change
git diff
git commit -am "Added amount check"
git log --oneline
