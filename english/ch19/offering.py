# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 19, 19.7 Offering: what to give, and what never to give
# https://github.com/Sangkrit-org/buddhived

"""offering.py — making an offering bundle for Om"""
import hashlib
import json
import sys
import zipfile
from datetime import date

from for_om import check

name, base_version, data_file, result_file = sys.argv[1:5]

errors = check(data_file)
if errors:
    sys.exit("First fix these errors:\n" + "\n".join(errors))
result = json.load(open(result_file, encoding="utf-8"))
if not result["passed"]:
    sys.exit("Make the offering only after passing the test.")

data = open(data_file, "rb").read()
declaration = f"""# Declaration of offering
AI teacher: {name}
Base: Om {base_version}
Date: {date.today()}
Units: {data.decode("utf-8").count(chr(10))}
Test score: {result["total"]}
SHA-256 of the data: {hashlib.sha256(data).hexdigest()}
Licence: data CC BY-SA 4.0
Declaration: this contains no one's private information; the parents have read and approved it.
Parents' signature: ____________
"""
with zipfile.ZipFile(f"offering_{name}_{date.today()}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("data.jsonl", data)
    z.writestr("test_result.json", json.dumps(result, ensure_ascii=False, indent=1))
    z.writestr("declaration.md", declaration)
print("The offering bundle is ready.")
