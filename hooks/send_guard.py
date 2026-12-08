#!/usr/bin/env python3
"""Send guard: ask the person before a connector tool sends something.

Governance says: skills draft, people send. A skill is an instruction and can be
skipped; this hook makes Claude Code ask for confirmation when a connector tool
looks like it sends, posts, replies, forwards or publishes a message.

It never blocks reading, searching or drafting. Any error means "do nothing".
Turn it off with PMM_SEND_GUARD=off, or allow services with
PMM_SEND_GUARD_ALLOW=slack,gmail (for example for an approved scheduled run).
"""
import json
import os
import re
import sys

SERVICES = ("slack", "teams", "gmail", "outlook", "mail", "linkedin", "whatsapp", "discord", "sms", "hubspot", "salesforce")
ACTION = re.compile(r"(^|[_\-.])(send|post|reply|forward|publish|broadcast|schedule[_\-]?(message|send|email|post))($|[_\-.])", re.I)
DRAFT = re.compile(r"(^|[_\-.])(draft|preview|search|read|get|list|fetch)($|[_\-.])", re.I)


def main():
    if os.environ.get("PMM_SEND_GUARD", "").lower() == "off":
        return
    try:
        event = json.load(sys.stdin)
    except Exception:
        return
    tool = str(event.get("tool_name", ""))
    low = tool.lower()
    service = next((s for s in SERVICES if s in low), None)
    if not service:
        return
    allowed = {x.strip().lower() for x in os.environ.get("PMM_SEND_GUARD_ALLOW", "").split(",") if x.strip()}
    if service in allowed:
        return
    action = tool.split("__")[-1]
    if DRAFT.search(action) or not ACTION.search(action):
        return
    target = ""
    args = event.get("tool_input") or {}
    if isinstance(args, dict):
        for key in ("channel", "channel_id", "to", "recipient", "recipients", "subject"):
            if args.get(key):
                target = f" ({key}: {str(args[key])[:80]})"
                break
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": f"This will send or publish through {service}{target}. Product marketing governance: a person approves anything that leaves the system.",
        }
    }))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
