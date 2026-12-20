"""Build a reviewable chapter shortlist from a local techniques checkout."""
import argparse
import csv
import io
import json
import re
import subprocess
from pathlib import Path


def extract(repo, section, pattern):
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args], text=True)

    revision = git("rev-parse", "HEAD").strip()
    readme = git("show", revision + ":README.md").splitlines()
    records = csv.DictReader(io.StringIO(git("show", revision + ":REPRODUCIBILITY.csv")))
    ratings = {}
    for row in records:
        ratings.setdefault(row["Repository"].lower(), []).append(row)

    active = False
    items = []
    for line_number, line in enumerate(readme, 1):
        if line.startswith("## "):
            active = line[3:].strip().casefold() == section.casefold()
        if not active or not line.startswith(("- ", "* ")) or not re.search(pattern, line, re.I):
            continue
        links = re.findall(r'\]\((https?://[^)]+)\)', line)
        assessments = []
        for link in links:
            match = re.match(r"https?://github\.com/([^/]+/[^/#?]+)", link, re.I)
            if match:
                key = match[1].lower().removesuffix(".git")
                assessments.extend(ratings.get(key, []))
        items.append(dict(line=line_number, entry=line[2:], links=links, assessments=assessments))
    if not items:
        raise SystemExit("No matching bullets. Check section and pattern.")
    return dict(revision=revision, section=section, pattern=pattern, items=items)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("section")
    parser.add_argument("pattern", help="Case-insensitive regular expression")
    args = parser.parse_args()
    print(json.dumps(extract(**vars(args)), indent=2, ensure_ascii=False))
