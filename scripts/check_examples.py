"""Check that code blocks in the chapters match the files in examples/.

A fenced block is checked when its first line is:
- a comment naming a file, such as "# tests/test_cli.py" (must match the full file), or
- "# excerpt: tests/test_cli.py" (the remaining lines must appear verbatim in that file).

The file is looked up in the example folder for that chapter (examples/chNN-*/).
Exits with status 1 on any mismatch.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^```(\w*)\n(.*?)^```", re.S | re.M)
PATH_COMMENT = re.compile(r"# ([\w./-]+\.(?:py|toml))\n")
EXCERPT_COMMENT = re.compile(r"# excerpt: ([\w./-]+\.(?:py|toml|md))\n")

# Blocks that can't carry a path comment: (chapter number, block's first line) -> file
EXTRA = {(6, "# Notes Manager"): "README.md"}


def check_chapter(chapter: Path, examples_dir: Path) -> tuple[int, list[str]]:
    errors = []
    checked = 0
    number = int(chapter.name[:2])
    folders = list(examples_dir.glob(f"ch{number:02d}-*"))
    if not folders:
        return 0, []
    example = folders[0]
    for match in FENCE.finditer(chapter.read_text()):
        block = match.group(2)
        first_line, _, rest = block.partition("\n")
        excerpt_match = EXCERPT_COMMENT.match(block)
        if excerpt_match:
            name = excerpt_match.group(1)
            target = example / name
            checked += 1
            if not target.exists():
                errors.append(f"{chapter.name}: {name} not found in {example.name}/")
            elif not rest or rest.rstrip("\n") not in target.read_text():
                errors.append(f"{chapter.name}: excerpt for {name} not found in {example.name}/{name}")
            continue
        name = EXTRA.get((number, first_line))
        if name is None:
            path_match = PATH_COMMENT.match(block)
            if not path_match:
                continue
            name = path_match.group(1)
        target = example / name
        checked += 1
        if not target.exists():
            errors.append(f"{chapter.name}: {name} not found in {example.name}/")
        elif target.read_text() != block:
            errors.append(f"{chapter.name}: block for {name} differs from {example.name}/{name}")
    return checked, errors


def main(docs_dir: Path = ROOT / "src/content/docs", examples_dir: Path = ROOT / "examples") -> int:
    errors = []
    checked = 0
    for chapter in sorted(docs_dir.glob("*/[0-9][0-9]-*.md")):
        c, e = check_chapter(chapter, examples_dir)
        checked += c
        errors.extend(e)
    for error in errors:
        print(error)
    print(f"Checked {checked} code blocks, {len(errors)} mismatches.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
