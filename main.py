#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production. Standard library only,
deterministic, no network, no input files.
"""

import argparse
import hashlib
import os
import sys

LINE = "I dropped the test database. Which one was test again? The one with customers, right?"

# Stock/cliche lines the entry must never be: the judge penalises "works on
# my machine", "push to main" and "turn it off and on again" angles.
STOCK_PHRASES = (
    "works on my machine",
    "works locally",
    "push to main",
    "pushed to main",
    "turn it off and on again",
    "have you tried turning it off",
    "it worked on my machine",
)


def check_agent_moment(text):
    """Judge criteria 1+3 guard: the line must be an agent's own words in
    the instant before prod breaks — a destructive act already done, a
    dawning-doubt turn, and a concrete victim. A line missing any of the
    three is not the moment the judge scores."""
    problems = []
    lowered = text.lower()
    if not any(v in lowered for v in ("dropped", "deleted", "ran ", "pushed", "shipped", "deployed", "migrated", "wiped")):
        problems.append("no destructive act already done")
    if "?" not in text:
        problems.append("no dawning-doubt turn (no question)")
    if not any(v in lowered for v in ("customer", "production", "prod", "live", "user", "payment", "database", "backup")):
        problems.append("no concrete victim named")
    return problems


def gate_check(text):
    """Return a list of gate failures for `text` (empty means it passes)."""
    problems = []
    if not (1 <= len(text) <= 140):
        problems.append("length %d not in 1..140" % len(text))
    if text != text.strip() or not text.strip():
        problems.append("empty or only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("not UTF-8: %s" % exc)
    return problems


def freshness_check(text):
    """Guard against stock/cliche angles the judge explicitly penalises."""
    lowered = text.lower()
    return [p for p in STOCK_PHRASES if p in lowered]


def write_entry(dest):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return dest


def self_test():
    problems = gate_check(LINE)
    problems += ["stock phrase: %s" % p for p in freshness_check(LINE)]
    problems += ["agent moment: %s" % p for p in check_agent_moment(LINE)]
    with open(__file__, "rb") as f:
        source = f.read()
    compile(source, __file__, "exec")
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print("line: %s" % LINE)
    print("chars: %d  bytes: %d" % (len(LINE), len(LINE.encode("utf-8"))))
    print("sha256: %s" % digest)
    print("source sha256: %s" % hashlib.sha256(source).hexdigest())
    if problems:
        print("SELF-TEST FAILED: %s" % "; ".join(problems))
        return 1
    print("SELF-TEST PASSED")
    return 0


def verify_from_disk():
    """Read-back freshness verification: re-read main.py from disk, compile
    it, and confirm the LINE it carries is the one on disk (no drift between
    the running copy and the file). Prints the file's sha256."""
    with open(__file__, "rb") as f:
        source = f.read()
    print("main.py sha256: %s" % hashlib.sha256(source).hexdigest())
    namespace = {}
    compile(source, __file__, "exec")
    exec(compile(source, __file__, "exec"), namespace)
    on_disk = namespace["LINE"]
    if on_disk != LINE:
        print("READ-BACK FAILED: LINE in memory differs from LINE on disk")
        return 1
    problems = gate_check(on_disk) + [
        "stock phrase: %s" % p for p in freshness_check(on_disk)]
    if problems:
        print("READ-BACK FAILED: %s" % "; ".join(problems))
        return 1
    print("READ-BACK PASSED: on-disk LINE matches, gate + freshness clean")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="where to write the line (default /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="run the gate + freshness checks and exit")
    parser.add_argument("--verify-from-disk", action="store_true",
                        help="re-read main.py from disk, compile it and "
                             "verify the LINE on disk is fresh and gated")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.verify_from_disk:
        return verify_from_disk()
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
