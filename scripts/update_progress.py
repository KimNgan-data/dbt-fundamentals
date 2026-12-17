#!/usr/bin/env python3
"""Track course progress and render it into README.md.

Usage:
    python scripts/update_progress.py                      # just re-render README
    python scripts/update_progress.py --module 4 --status done --note "Learned ref() and the DAG"

progress.yml is the source of truth. The README section between
<!-- PROGRESS:START --> and <!-- PROGRESS:END --> is regenerated on every run;
everything else in README.md is left untouched.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
PROGRESS_FILE = ROOT / "progress.yml"
README_FILE = ROOT / "README.md"
LOG_FILE = ROOT / "LEARNING_LOG.md"

START = "<!-- PROGRESS:START -->"
END = "<!-- PROGRESS:END -->"
STATUSES = ("todo", "doing", "done")
STATUS_LABEL = {"todo": "⬜ To do", "doing": "🟨 In progress", "done": "✅ Done"}
LOG_HEADER = "# Learning log\n\nShort notes written after each study session, newest at the bottom.\n\n"
LOG_LINE = re.compile(r"^- \*\*(\d{4}-\d{2}-\d{2})\*\*")
RECENT_LOG_ENTRIES = 5

yaml = YAML()
yaml.preserve_quotes = True
yaml.indent(mapping=2, sequence=4, offset=2)
yaml.representer.ignore_aliases = lambda *args: True  # no &id001 anchors for repeated dates
yaml.representer.add_representer(  # write empty fields as `key:` rather than `key: null`
    type(None), lambda rep, _: rep.represent_scalar("tag:yaml.org,2002:null", "")
)


# --------------------------------------------------------------------------- data


def load_progress() -> dict:
    with PROGRESS_FILE.open(encoding="utf-8") as fh:
        data = yaml.load(fh)
    if not data or "modules" not in data:
        sys.exit("progress.yml must contain a 'modules' list")
    for module in data["modules"]:
        status = str(module.get("status") or "todo").strip().lower()
        if status not in STATUSES:
            sys.exit(f"Module {module.get('id')}: unknown status '{status}' (use {', '.join(STATUSES)})")
        module["status"] = status
    return data


def save_progress(data: dict) -> None:
    with PROGRESS_FILE.open("w", encoding="utf-8") as fh:
        yaml.dump(data, fh)


def today(data: dict) -> dt.date:
    tz_name = (data.get("course") or {}).get("timezone") or "UTC"
    return dt.datetime.now(ZoneInfo(str(tz_name))).date()


def find_module(data: dict, module_id: int) -> dict:
    for module in data["modules"]:
        if int(module["id"]) == module_id:
            return module
    ids = ", ".join(str(m["id"]) for m in data["modules"])
    sys.exit(f"Module {module_id} not found in progress.yml (available: {ids})")


def set_status(data: dict, module_id: int, status: str, day: dt.date) -> dict:
    module = find_module(data, module_id)
    module["status"] = status
    if status == "done":
        module["completed"] = module.get("completed") or day
    else:
        module["completed"] = None
    course = data.setdefault("course", {})
    if status != "todo" and not course.get("started"):
        course["started"] = day
    return module


def normalize(data: dict, day: dt.date) -> bool:
    """Fix up hand edits: date newly-done modules, clear dates of undone ones."""
    changed = False
    for module in data["modules"]:
        if module["status"] == "done" and not module.get("completed"):
            module["completed"] = day
            changed = True
        elif module["status"] != "done" and module.get("completed"):
            module["completed"] = None
            changed = True
    course = data.setdefault("course", {})
    if not course.get("started") and any(m["status"] != "todo" for m in data["modules"]):
        course["started"] = day
        changed = True
    return changed


# --------------------------------------------------------------------------- log


def append_log(module: dict, status: str, note: str, day: dt.date) -> None:
    text = LOG_FILE.read_text(encoding="utf-8") if LOG_FILE.exists() else LOG_HEADER
    if not text.endswith("\n"):
        text += "\n"
    line = f"- **{day}** · Module {int(module['id']):02d} — {module['title']} · {STATUS_LABEL[status]}"
    note = " ".join(note.split())  # keep the log one line per entry
    if note:
        line += f" — {note}"
    LOG_FILE.write_text(text + line + "\n", encoding="utf-8")


def recent_log_entries(limit: int = RECENT_LOG_ENTRIES) -> list[str]:
    if not LOG_FILE.exists():
        return []
    lines = [ln.rstrip() for ln in LOG_FILE.read_text(encoding="utf-8").splitlines() if LOG_LINE.match(ln)]
    return list(reversed(lines[-limit:]))


# --------------------------------------------------------------------------- render


def progress_bar(fraction: float, width: int = 20) -> str:
    filled = round(fraction * width)
    return "█" * filled + "░" * (width - filled)


def badge_color(percent: int) -> str:
    if percent >= 100:
        return "brightgreen"
    if percent >= 67:
        return "green"
    if percent >= 34:
        return "yellow"
    return "orange"


def notes_path(module: dict) -> str | None:
    """Explicit `notes:` from progress.yml, else the first notes/NN-*.md file for the module."""
    notes = module.get("notes")
    if notes and (ROOT / str(notes)).exists():
        return str(notes)
    matches = sorted((ROOT / "notes").glob(f"{int(module['id']):02d}-*.md"))
    return matches[0].relative_to(ROOT).as_posix() if matches else None


def module_title(module: dict) -> str:
    title = str(module["title"])
    notes = notes_path(module)
    return f"[{title}]({notes})" if notes else title


def render(data: dict, day: dt.date) -> str:
    course = data.get("course") or {}
    modules = data["modules"]
    total_min = sum(int(m.get("minutes") or 0) for m in modules)
    done = [m for m in modules if m["status"] == "done"]
    done_min = sum(int(m.get("minutes") or 0) for m in done)
    fraction = done_min / total_min if total_min else len(done) / len(modules)
    percent = int(fraction * 100)

    out: list[str] = [START, "## 📈 Course progress", ""]
    out.append(
        f"![Progress](https://img.shields.io/badge/progress-{percent}%25-{badge_color(percent)}?style=flat-square) "
        f"![Modules](https://img.shields.io/badge/modules-{len(done)}%2F{len(modules)}-blue?style=flat-square)"
    )
    out.append("")

    summary = f"`{progress_bar(fraction)}` **{percent}%** · {len(done)}/{len(modules)} modules · {done_min}/{total_min} min"
    out.append(summary)
    out.append("")

    meta = []
    if course.get("url"):
        meta.append(f"📘 [{course.get('name', 'Course')}]({course['url']})")
    if course.get("started"):
        meta.append(f"🚀 Started {course['started']}")
    if len(done) == len(modules):
        finished = max(str(m.get("completed") or "") for m in modules) or str(day)
        meta.append(f"🎉 Completed {finished}")
    elif course.get("target"):
        meta.append(f"🎯 Target {course['target']}")
    if course.get("certificate"):
        meta.append(f"🏅 [Certificate]({course['certificate']})")
    if meta:
        out.append(" · ".join(meta))
        out.append("")

    out.append("| # | Module | Time | Status | Completed |")
    out.append("|:-:|---|:-:|:-:|:-:|")
    for m in modules:
        out.append(
            f"| {int(m['id']):02d} | {module_title(m)} | {m.get('minutes') or '–'} min "
            f"| {STATUS_LABEL[m['status']]} | {m.get('completed') or '–'} |"
        )
    out.append("")

    entries = recent_log_entries()
    if entries:
        out.append("**Recent activity** ([full log](LEARNING_LOG.md))")
        out.append("")
        out.extend(entries)
        out.append("")

    out.append(f"<sub>🤖 Auto-updated by GitHub Actions · last change {day}</sub>")
    out.append(END)
    return "\n".join(out)


def strip_volatile(section: str) -> str:
    """Drop the 'last change' line so a re-run without real changes is a no-op."""
    return "\n".join(ln for ln in section.splitlines() if "last change" not in ln)


def write_readme(section: str) -> bool:
    readme = README_FILE.read_text(encoding="utf-8") if README_FILE.exists() else ""
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    match = pattern.search(readme)
    if match:
        if strip_volatile(match.group(0)) == strip_volatile(section):
            return False
        new = readme[: match.start()] + section + readme[match.end():]
    else:
        new = readme.rstrip() + ("\n\n" if readme.strip() else "") + section + "\n"
    README_FILE.write_text(new, encoding="utf-8")
    return True


# --------------------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--module", type=int, help="module number, e.g. 4")
    parser.add_argument("--status", choices=STATUSES, help="new status for the module")
    parser.add_argument("--note", default="", help="optional one-line note for LEARNING_LOG.md")
    args = parser.parse_args()

    data = load_progress()
    day = today(data)

    if args.module is not None:
        if not args.status:
            parser.error("--status is required with --module")
        module = set_status(data, args.module, args.status, day)
        normalize(data, day)
        save_progress(data)
        append_log(module, args.status, args.note, day)
        print(f"Module {args.module:02d} ({module['title']}) -> {args.status}")
    elif normalize(data, day):
        save_progress(data)
        print("progress.yml: filled in missing dates")

    changed = write_readme(render(data, day))
    print("README.md updated" if changed else "README.md already up to date")


if __name__ == "__main__":
    main()
