"""Fridge complaint one-liner for make.fun.

The joke: the owner treats the fridge like a search engine at 2 a.m.,
re-opening it as if the contents might have refreshed. The program is
deterministic (no randomness, no network, stdlib only) and writes
exactly one line to /output/entry.txt, so both grader runs produce
byte-identical output.
"""

import os

LINE = "You open me at 2 a.m., stare like the answer has changed, then close me — I'm a fridge, not a search engine with snacks."


def main() -> None:
    # Gate checks: one line, 1-280 Unicode code points, not blank.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 280
    assert LINE.strip()

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Local mirror for testing when /output is shared; the graded
    # artifact is /output/entry.txt above, so a read-only working
    # directory must never fail the run.
    if out_dir == "/output":
        try:
            os.makedirs("output", exist_ok=True)
            with open(os.path.join("output", "entry.txt"), "wb") as f:
                f.write(data)
            os.chmod(os.path.join("output", "entry.txt"), 0o644)
        except OSError:
            pass


if __name__ == "__main__":
    main()
