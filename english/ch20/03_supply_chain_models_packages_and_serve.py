# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 20, 20.6 Supply chain: models, packages and servers
# https://github.com/Sangkrit-org/buddhived

import hashlib


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for piece in iter(lambda: f.read(1 << 20), b""):
            h.update(piece)
    return h.hexdigest()


EXPECTED = "..."        # the hash given on the model's official page
assert sha256("model.gguf") == EXPECTED, "The file has been altered: do not run it!"
