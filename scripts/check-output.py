#!/usr/bin/env python3
"""Shortcut: runs the output check that ships with the messaging-check skill."""
import pathlib, runpy, sys
target = pathlib.Path(__file__).resolve().parent.parent / ".claude/skills/messaging-check/scripts/check-output.py"
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
