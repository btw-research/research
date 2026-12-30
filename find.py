#!/usr/bin/env python3
"""Search the local catalogue. Check the scope of each suggested result."""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata


BASE = Path(__file__).resolve().parent
TEXT = ("id", "repo", "question", "claim", "assumptions", "disqualifier",
        "command", "expected", "limits", "terms", "notice", "credit", "next_question")
STOP = set("""
    a an and are as at be by can could did do does for from have how i if in into is
    it its me might my of on or that the these this to we what when where which why
    will with would you your
""".split())


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"), object_pairs_hook=unique)


def valid_text(value):
    return isinstance(value, str) and value.strip() and value.isprintable()


def valid_path(path):
    return (valid_text(path) and re.fullmatch(r"[\w.-]+(/[\w.-]+)*(#[\w-]+)?", path, re.ASCII)
            and all(part not in (".", "..") for part in path.split("#")[0].split("/")))


def validate(entries, releases):
    if not isinstance(entries, list) or not entries or not isinstance(releases, dict):
        raise ValueError("expected a nonempty entries array and a releases object")
    ids = set()
    for index, row in enumerate(entries):
        if not isinstance(row, dict) or set(row) != {*TEXT, "keywords", "corrections", "evidence"}:
            raise ValueError(f"wrong fields in entries[{index}]")
        for key in TEXT:
            if not valid_text(row[key]):
                raise ValueError(f"invalid {key} in entries[{index}]")
        name = row["id"]
        for key in ("id", "repo"):
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", row[key]):
                raise ValueError(f"invalid {key} in {name}")
        if name in ids:
            raise ValueError(f"duplicate id {name}")
        ids.add(name)
        for key in ("keywords", "corrections"):
            if not isinstance(row[key], list) or not all(map(valid_text, row[key])):
                raise ValueError(f"invalid {key} in {name}")
        evidence = row["evidence"]
        if not row["keywords"] or not isinstance(evidence, list) or not evidence or not valid_path(row["notice"]):
            raise ValueError(f"check keywords, evidence and notice in {name}")
        for item in evidence:
            if (not isinstance(item, dict) or set(item) != {"path", "detail"}
                    or not valid_path(item["path"]) or not valid_text(item["detail"])):
                raise ValueError(f"bad evidence in {name}")

    diff = {row["repo"] for row in entries} ^ releases.keys()
    if diff:
        raise ValueError(f"entries and releases disagree on {sorted(diff)}")
    for repo, release in releases.items():
        if not isinstance(release, dict) or set(release) != {"commit", "archive_sha256"}:
            raise ValueError(f"wrong release fields for {repo}")
        for key, size in (("commit", 40), ("archive_sha256", 64)):
            digest = release[key]
            if not valid_text(digest) or not re.fullmatch("[0-9a-f]{%d}" % size, digest):
                raise ValueError(f"invalid {key} for {repo}")


def load():
    entries, releases = read("entries.json"), read("releases.json")
    validate(entries, releases)
    for row in entries:
        release = releases[row["repo"]]
        root = "https://github.com/btw-research/" + row["repo"]
        blob = root + "/blob/" + release["commit"] + "/"
        row.update(release, source=root + "/tree/" + release["commit"],
                   citation=blob + "CITATION.cff", notice_url=blob + row["notice"])
        for item in row["evidence"]:
            item["url"] = blob + item["path"]
    return entries


def normalized_text(text, *, expand=False):
    # Keep decimal measurements intact and distinguish angstroms from the article "a".
    text = unicodedata.normalize("NFC", text.replace("_", " "))
    # Leave the initial letter of “ångström” alone. Accept e.g. 2.85Å too.
    text = re.sub(r"(?<![^\W\d])[Åå](?!\w)", " angstrom ", text)
    split = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", text)
    split = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", split)
    if expand:
        text += " " + split
    normalized = unicodedata.normalize("NFKD", text.casefold())
    normalized = "".join(c for c in normalized if not unicodedata.combining(c))
    # Split adjacent units as well as “16-bit” or “16 bit”.
    normalized = re.sub(r"(?<=\d)(?=(?:angstrom|nm|pm|bit|ms|hz)s?\b)", " ", normalized)
    return normalized.replace("c++", "cpp")


def tokens(text, *, expand=False):
    return re.findall(r"[0-9]+\.[0-9]+|[^\W_]+", normalized_text(text, expand=expand))


def measurements(text):
    """Keep a few explicit number-unit pairs together. No unit conversion."""
    items = tokens(text)
    return {(value, unit.removesuffix("s") if unit not in ("ms", "hz") else unit)
            for value, unit in zip(items, items[1:])
            if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value)
            and re.fullmatch(r"angstroms?|nm|pm|bits?|ms|hz", unit)}


def words(text, *, expand=True):
    for word in set(tokens(text, expand=expand)) - STOP:
        if expand and word == "python3":
            yield "python"
        if len(word) > 4 and word.endswith("ies"):
            word = word[:-3] + "y"
        elif word.endswith(("sses", "ches", "xes", "shes")):
            word = word[:-2]
        elif len(word) > 3 and not word.endswith(("ss", "is", "us")):
            word = word.removesuffix("s")
        yield word


def search(rows, query):
    # Index both full identifiers and their parts, but only count each
    # original query term once, whether joined by spaces or punctuation.
    need = set(words(query, expand=False))
    units = measurements(query)
    phrase = normalized_text(query).strip()
    hits = []
    for row in rows:
        evidence_text = " ".join(
            item["path"] + " " + item["detail"] for item in row["evidence"]
        )
        problem_text = " ".join((
            row["question"], row["claim"], row["assumptions"], row["disqualifier"],
            row["limits"], row["next_question"], *row["keywords"],
        ))
        component_text = " ".join((
            row["id"], row["repo"], evidence_text, row["command"], row["expected"],
        ))
        if units and not units <= measurements(problem_text + " " + component_text):
            continue
        problem = need & set(words(problem_text))
        component = need & set(words(component_text))
        hit = problem | component
        exact = query.strip().casefold() in (row["id"], row["repo"], row["question"].casefold())
        # A named component such as QLinearMatMul can stand alone.
        if len(need) == 1:
            exact |= any(phrase == normalized_text(term) and len(set(words(term))) > 1
                         for term in row["keywords"])
        # A single shared word is usually incidental (for example, "rings" in
        # an unrelated query). Exact catalogue identifiers and questions remain
        # directly addressable. Short free-text searches need all their terms.
        confident = (
            bool(need)
            and len(hit) >= max(2, min(3, len(need)))
            and len(hit) / len(need) >= 0.6
            and max(len(problem), len(component)) >= 2
        )
        if exact or confident:
            # A term in a command or file name is stronger evidence of a
            # component lookup than the same word in a result description.
            names = " ".join([row["command"], row["repo"], row["id"],
                              *(item["path"].split("#", 1)[0] for item in row["evidence"])])
            named = need & set(words(names))
            keyword = any(need == set(words(term, expand=False)) for term in row["keywords"])
            in_keyword = any(phrase in normalized_text(term) for term in row["keywords"])
            title = len(need & set(words(row["question"])))
            score = (exact, len(hit), keyword, in_keyword, title, max(len(problem), len(component)),
                     len(named), len(problem))
            hits.append((score, dict(row, matched=sorted(hit))))
    return [row for _, row in sorted(hits, key=lambda pair: pair[0], reverse=True)]


def display(row, full):
    print(row["id"], "—", row["question"])
    if row.get("matched"):
        print("  Words matched", ", ".join(row["matched"]))
    print(" ", row["claim"])
    print("  Assumes", row["assumptions"])
    print("  Countercheck", row["disqualifier"])
    print("  Limit", row["limits"])
    print("  Source", row["source"])
    if full:
        print("  Run in a separate checkout of", row["repo"], "at the revision above →", row["command"])
        print(" ", row["expected"])
        for item in row["evidence"]:
            print(" ", item["detail"], item["url"])
        print(" ", row["terms"], row["notice_url"])
        print(" ", row["credit"], row["citation"])
        print("  Archive SHA-256", row["archive_sha256"])
        print("  Corrections", " / ".join(row["corrections"]) or "None recorded")
        print("  Next", row["next_question"])
    else:
        print("  Details with --id", row["id"])


def question_index(rows):
    """Generate the question table in the README from the same records."""
    lines = ["| Question | Project | First check |", "| --- | --- | --- |"]
    for row in rows:
        question = row["question"].replace("|", r"\|")
        source = f'[{row["repo"]}]({row["source"]})'
        application = next((item for item in row["evidence"]
                            if item["path"].startswith("APPLICATIONS.md#")), None)
        if application:
            question = f'[{question}]({application["url"]})'
        first = next((item for item in row["evidence"] if item != application),
                     row["evidence"][0])
        name = first["path"].split("#")[0].split("/")[-1]
        lines.append(f'| {question} | {source} | [{name}]({first["url"]}) |')
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="question or keywords")
    parser.add_argument("--json", action="store_true", help="return full entries as a JSON array")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="list IDs and questions (default)")
    mode.add_argument("--id", help="show one result with checks, limits and citations")
    mode.add_argument("--markdown", action="store_true", help="print the question index")
    args = parser.parse_args()
    if args.query and (args.list or args.id is not None or args.markdown):
        parser.error("supply a query, --list, --markdown or --id separately")
    if args.markdown and args.json:
        parser.error("choose one of --markdown and --json")
    try:
        rows = load()
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.id is not None:
        rows = [row for row in rows if row["id"] == args.id]
    elif args.query:
        rows = search(rows, " ".join(args.query))
    if args.markdown:
        print(question_index(rows))
    elif args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    elif not rows:
        print("No match. Try a different keyword or use --list.")
    else:
        if args.query:
            print("Possible matches by keyword. Check the assumptions and limits.\n")
        for row in rows:
            if args.list or (not args.query and args.id is None):
                print(row["id"], "—", row["question"])
            else:
                display(row, args.id is not None)
    return 0 if rows else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
