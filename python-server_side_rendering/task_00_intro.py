#!/usr/bin/env python3
"""Generate one invitation per guest."""
import re
from pathlib import Path


def generate_invitations(template, attendees):
    """Validate the complete batch before writing numbered invitations."""
    if not isinstance(template, str):
        print(f"Invalid template type: {type(template).__name__}.")
        return
    if not isinstance(attendees, list):
        print(f"Invalid attendees type: {type(attendees).__name__}, "
              "expected a list of dictionaries.")
        return
    for guest in attendees:
        if not isinstance(guest, dict):
            print(f"Invalid attendee type: {type(guest).__name__}, "
                  "expected a dictionary.")
            return
    if not template.strip():
        print("Template is empty, no output files generated.")
        return
    if not attendees:
        print("No data provided, no output files generated.")
        return

    for index, guest in enumerate(attendees, 1):
        def substitute(match):
            value = guest.get(match.group(1))
            return "N/A" if value is None or value == "" else str(value)

        invitation = re.sub(r"\{(\w+)\}", substitute, template)
        path = Path(f"output_{index}.txt")
        try:
            path.write_text(invitation, encoding="utf-8")
        except OSError as error:
            print(f"Could not write {path}: {error}")
