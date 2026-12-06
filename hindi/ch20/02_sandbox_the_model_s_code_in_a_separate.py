# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 20, 20.5 Sandbox: मॉडल का कोड अलग पिंजरे में
# https://github.com/Sangkrit-org/buddhived

import subprocess
import uuid


def pinjre_mein(code: str, samay: int = 10) -> str:
    """मॉडल का लिखा Python बिना नेटवर्क वाले, सीमित Docker पिंजरे में चलाओ।"""
    naam = "pinjra-" + uuid.uuid4().hex[:8]
    aadesh = ["docker", "run", "--rm", "-i", "--name", naam,
              "--network", "none",              # इण्टरनेट नहीं
              "--memory", "256m", "--cpus", "0.5",
              "--pids-limit", "64",             # अनगिनत प्रक्रियाएँ नहीं
              "--read-only", "--tmpfs", "/tmp:size=16m",
              "--user", "65534:65534",          # अधिकार-हीन उपयोगकर्ता
              "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
              "python:3.12-slim", "python", "-"]
    try:
        r = subprocess.run(aadesh, input=code, capture_output=True,
                           text=True, timeout=samay)
        return (r.stdout + r.stderr)[-2000:]
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", naam], capture_output=True)
        return "समय-सीमा पार: पिंजरा बन्द किया।"


print(pinjre_mein("print(sum(range(101)))"))                                 # 5050
print(pinjre_mein("import urllib.request as u; u.urlopen('http://example.com')"))  # नेटवर्क की त्रुटि
