# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 3, 3.6 SQL: डेटा से प्रश्न पूछने की भाषा
# https://github.com/Sangkrit-org/buddhived

import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE bikri (vastu TEXT, matra REAL, dar REAL)")
con.executemany("INSERT INTO bikri VALUES (?, ?, ?)",
                [("चीनी", 2, 45), ("दाल", 1.5, 120), ("चीनी", 1, 45)])
for pankti in con.execute(
        "SELECT vastu, SUM(matra * dar) AS rakam FROM bikri GROUP BY vastu ORDER BY rakam DESC"):
    print(pankti)
