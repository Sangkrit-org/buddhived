# AGENTS.md: the assistant project
- run: `python assistant.py`; test: `pytest -q`
- every new tool: docstring, types, and at least one test in tests/
- only read-only tools go in NO_ASK; never a tool that deletes or sends money
- do not add a new library without asking; do not change the files in assistant_data/
