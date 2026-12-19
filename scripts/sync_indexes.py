"""Update the ✅ marks and "Researched so far" counts in every area index.

Run:  python scripts/sync_indexes.py
Also prints the next starter pages to research per area:  python scripts/sync_indexes.py --next 10
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINE = re.compile(r"^- (✅ )?\[\[([^\]|]+)\|([^\]]+)\]\]\s*$")


def main():
    want = int(sys.argv[sys.argv.index("--next") + 1]) if "--next" in sys.argv else 0
    files = {p.stem: p for p in ROOT.rglob("*.md") if ".git" not in p.parts}
    for idx in sorted((ROOT / "05-Resources").glob("*/00-*-index.md")):
        if idx.stem == "00-world-topics-index":
            continue
        lines = idx.read_text(encoding="utf-8").splitlines()
        done = total = 0
        todo = []
        for i, l in enumerate(lines):
            m = LINE.match(l)
            if not m:
                continue
            slug, title = m.group(2), m.group(3)
            total += 1
            p = files.get(slug)
            ok = p is not None and "status: to-research" not in p.read_text(encoding="utf-8")
            done += ok
            lines[i] = f"- {'✅ ' if ok else ''}[[{slug}|{title}]]"
            if not ok and p is not None and len(todo) < want:
                todo.append((slug, title, str(p.relative_to(ROOT))))
        text = "\n".join(lines) + "\n"
        text = re.sub(r"Researched so far: \*\*\d+ of \d+\*\*", f"Researched so far: **{done} of {total}**", text)
        idx.write_text(text, encoding="utf-8")
        print(f"{idx.stem}: {done}/{total}")
        for slug, title, path in todo:
            print(f"  NEXT\t{slug}\t{title}\t{path}")


if __name__ == "__main__":
    main()
