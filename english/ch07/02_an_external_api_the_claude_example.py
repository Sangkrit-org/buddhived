# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 7, 7.3 An external API: the Claude example
# https://github.com/Sangkrit-org/buddhived

import anthropic

client = anthropic.Anthropic()          # takes the key from ANTHROPIC_API_KEY automatically
reply = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=500,
    system="You are an assistant who writes in simple language for village shopkeepers.",
    messages=[{"role": "user", "content": "Write a three-line notice of the Diwali discount."}],
)
print(reply.content[0].text)
print("tokens:", reply.usage.input_tokens, "+", reply.usage.output_tokens)
