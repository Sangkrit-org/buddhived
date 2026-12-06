# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 3, 3.5 Data from JSON and APIs
# https://github.com/Sangkrit-org/buddhived

import json

reply = '{"city": "Lucknow", "temperature": [21, 23, 25, 24]}'
d = json.loads(reply)
print(d["city"], sum(d["temperature"]) / len(d["temperature"]))
print(json.dumps(d, ensure_ascii=False, indent=2))
