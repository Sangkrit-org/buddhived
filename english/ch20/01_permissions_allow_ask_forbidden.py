# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 20, 20.4 Permissions: allow, ask, forbidden
# https://github.com/Sangkrit-org/buddhived

POLICY = {
    "search_knowledge": "allow",     # search in the knowledge base
    "make_exercise": "allow",
    "write_file": "ask",             # only in the work folder
    "send_message": "forbidden",
}


def run_with_policy(tool: str, func, **args):
    level = POLICY.get(tool, "forbidden")
    if level == "forbidden":
        return f"'{tool}' is not permitted."
    if level == "ask":
        print(f"The agent wants to run '{tool}':")
        for k, v in args.items():
            print(f"   {k} = {str(v)[:300]}")
        if input("Allow? (yes/no) ").strip().lower() != "yes":
            return "The human refused."
    return func(**args)
