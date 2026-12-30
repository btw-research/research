#!/usr/bin/env python3
"""Check the index or a saved GitHub source archive without extracting it."""
import argparse
import hashlib
from pathlib import Path
import re
import tarfile

import find


def check_index(rows, text=None):
    if text is None:
        text = (find.BASE / "README.md").read_text(encoding="utf-8")
    block = "<!-- questions -->\n" + find.question_index(rows) + "\n<!-- /questions -->"
    if text.count(block) != 1 or text.count("<!-- questions -->") != 1:
        raise ValueError("README question index differs from find.py --markdown")
    downloads = re.findall(r"\]\((https://codeload\.github\.com/[^)]+)\)", text)
    revisions = {row["repo"]: row["commit"] for row in rows}
    example = "https://codeload.github.com/btw-research/subset-lists/tar.gz/"
    if "subset-lists" not in revisions or downloads != [example + revisions["subset-lists"]]:
        raise ValueError("README archive example must point to the recorded Subset Lists revision")


def headings(text):
    """Recognize simple ATX headings used in these records, excluding examples."""
    fence = None
    comment = False
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}[ \t]*", line):
                fence = None
            continue
        if comment:
            comment = "-->" not in line
            continue
        marker = re.match(r" {0,3}(?:(?:[-*+]|[0-9]+[.)])[ \t]+)?(`{3,}|~{3,})", line)
        if marker:
            fence = marker[1]
            continue
        if "<!--" in line:
            comment = "-->" not in line.split("<!--", 1)[1]
            continue
        # The catalogue cites column-one headings only. Indented lines
        # include examples nested under lists, even inside fenced blocks.
        title = re.fullmatch(r"#{1,6}[ \t]+(.+)", line)
        if title:
            yield re.sub(r"[ \t]+#+[ \t]*$", "", title[1]).strip()


def check_anchor(name, anchor, content):
    if re.fullmatch(r"L[0-9]+(-L[0-9]+)?", anchor):
        lines = list(map(int, re.findall("[0-9]+", anchor)))
        if 1 <= lines[0] <= lines[-1] <= len(content.splitlines()):
            return
    elif name.endswith(".md"):
        # Records use simple, unique headings for these fragments.
        ids = [re.sub(r"[^\w\s-]", "", h.lower()).strip().replace(" ", "-")
               for h in headings(content.decode("utf-8"))]
        if ids.count(anchor) == 1:
            return
    raise ValueError(f"unresolved or ambiguous reference {name}#{anchor}")


def check_archive(rows, repo, path):
    entries = [row for row in rows if row["repo"] == repo]
    if not entries:
        raise ValueError(f"unknown project {repo}")
    record = entries[0]
    prefix = repo + "-" + record["commit"] + "/"
    targets = {"README.md", "CITATION.cff", "LICENSE"}
    for row in entries:
        targets.add(row["notice"])
        targets.update(item["path"] for item in row["evidence"])
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != record["archive_sha256"]:
            raise ValueError(f"{repo} archive bytes differ from the recorded download")
        stream.seek(0)
        with tarfile.open(fileobj=stream, mode="r:gz") as archive:
            files = {}
            for member in archive:
                if member.isdir() and member.name + "/" == prefix:
                    continue
                if not member.name.startswith(prefix):
                    raise ValueError(f"unexpected project or revision in {path}")
                name = member.name[len(prefix):]
                if not find.valid_path(name) or "#" in name:
                    raise ValueError(f"unexpected path {name}")
                if member.isdir():
                    continue
                if not member.isfile() or name in files:
                    raise ValueError(f"unexpected entry {name}")
                files[name] = member
            for target in sorted(targets):
                name, _, anchor = target.partition("#")
                if name not in files:
                    raise ValueError(f"missing {target} in {repo}")
                if anchor:
                    check_anchor(name, anchor, archive.extractfile(files[name]).read())
    return len(targets)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", nargs=2, metavar=("PROJECT", "TAR.GZ"),
                        action="append", default=[], help="check a local file, repeat as needed")
    args = parser.parse_args()
    try:
        rows = find.load()
        check_index(rows)
        print("Checked the question index for", len(rows), "results")
        for repo, path in args.archive:
            count = check_archive(rows, repo, Path(path))
            print(f"{repo} · archive, revision and {count} references checked")
    except (OSError, ValueError, tarfile.TarError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
