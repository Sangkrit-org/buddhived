# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.4 Decisions and repetition
# https://github.com/Sangkrit-org/buddhived

temperature = 34
if temperature > 35:
    print("It is very hot, keep drinking water.")
elif temperature > 25:
    print("The weather is pleasant.")
else:
    print("It is cold, wear a sweater.")

for i in range(1, 6):
    print("5 ×", i, "=", 5 * i)

count = 0
while count < 3:
    count += 1
print("Count complete:", count)
