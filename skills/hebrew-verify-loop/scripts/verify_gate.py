#!/usr/bin/env python3
"""Stop hook: משימה עם צ'קליסט פתוח לא נגמרת בלי אישור של הבודק.

אין צ'קליסט ב-.claude/verify/checklist.md: לא מתערבים.
יש צ'קליסט: חוסמים את הסיום עד שההודעה האחרונה כוללת VERIFY: PASS,
ולכל היותר MAX_ROUNDS פעמים בשיחה. אחרי זה משחררים ומזהירים.
"""
import json
import os
import sys
from pathlib import Path

MAX_ROUNDS = 3
PASS_MARK = "VERIFY: PASS"

data = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".")
vdir = root / ".claude" / "verify"
checklist = vdir / "checklist.md"
if not checklist.exists():
    sys.exit(0)

state_file = vdir / "rounds.json"
try:
    state = json.loads(state_file.read_text(encoding="utf-8"))
except (OSError, ValueError):
    state = {}
sid = data.get("session_id", "default")
rounds = state.get(sid, 0)
last = data.get("last_assistant_message") or ""


def finish(new_name, warning=None):
    checklist.replace(vdir / new_name)
    state.pop(sid, None)
    state_file.write_text(json.dumps(state), encoding="utf-8")
    if warning:
        print(json.dumps({"systemMessage": warning}))
    sys.exit(0)


if PASS_MARK in last:
    finish("checklist.done.md")

if rounds >= MAX_ROUNDS:
    finish("checklist.unverified.md",
           f"Verify loop: stopped after {MAX_ROUNDS} rounds without PASS. "
           "Check .claude/verify/checklist.unverified.md yourself.")

state[sid] = rounds + 1
state_file.write_text(json.dumps(state), encoding="utf-8")
print(json.dumps({
    "decision": "block",
    "reason": (
        f"Verification round {rounds + 1} of {MAX_ROUNDS}. "
        "Send the verifier subagent to check the work against "
        ".claude/verify/checklist.md. Fix every item it reports as FAIL, "
        "then send it again. Only when its report ends with PASS, finish "
        "your message with the line: VERIFY: PASS"
    ),
}))
