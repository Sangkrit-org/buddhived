# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 20, 20.5 Sandbox: the model’s code in a separate cage
# https://github.com/Sangkrit-org/buddhived

import subprocess
import uuid


def in_sandbox(code: str, seconds: int = 10) -> str:
    """Run model-written Python in a limited Docker cage with no network."""
    name = "cage-" + uuid.uuid4().hex[:8]
    command = ["docker", "run", "--rm", "-i", "--name", name,
               "--network", "none",              # no internet
               "--memory", "256m", "--cpus", "0.5",
               "--pids-limit", "64",             # no endless processes
               "--read-only", "--tmpfs", "/tmp:size=16m",
               "--user", "65534:65534",          # an unprivileged user
               "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
               "python:3.12-slim", "python", "-"]
    try:
        r = subprocess.run(command, input=code, capture_output=True,
                           text=True, timeout=seconds)
        return (r.stdout + r.stderr)[-2000:]
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", name], capture_output=True)
        return "Time limit passed: the cage was shut."


print(in_sandbox("print(sum(range(101)))"))                                 # 5050
print(in_sandbox("import urllib.request as u; u.urlopen('http://example.com')"))  # a network error
