"""Pack the vault into app/vault.json for the second brain app.

Run from anywhere:  python scripts/build_app.py
Starter pages (status: to-research) are stored without a body; the app rebuilds
their template, which keeps the file small.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", "app", "dashboard-data", "scripts", ".obsidian"}
LINK = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")


def front(text):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    meta = {}
    for line in text[3:end].strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip() for x in v[1:-1].split(",") if x.strip()]
            meta[k.strip()] = v
    return meta, text[end + 4:].lstrip("\n")


def main():
    notes = []
    for p in sorted(ROOT.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if rel.parts[0] in SKIP:
            continue
        text = p.read_text(encoding="utf-8")
        meta, body = front(text)
        m = re.search(r"^# (.+)$", body, re.M)
        title = m.group(1).strip() if m else p.stem
        n = {"s": p.stem, "t": title, "p": str(rel.parent).replace("\\", "/")}
        if meta.get("status"):
            n["st"] = meta["status"]
        for k, short in (("area", "a"), ("section", "sec"), ("updated", "u"), ("type", "ty")):
            if meta.get(k):
                n[short] = meta[k]
        if meta.get("tags"):
            n["tg"] = meta["tags"]
        links = sorted({l.strip() for l in LINK.findall(body)})
        if meta.get("status") == "to-research":
            idx = next((l for l in links if l.startswith("00-")), None)
            n["x"] = idx
            n["l"] = [idx] if idx else []
        else:
            n["b"] = body
            n["l"] = links
        notes.append(n)
    prog = json.loads((ROOT / "progress.json").read_text(encoding="utf-8"))
    out = {"notes": notes, "progress": prog}
    (ROOT / "app").mkdir(exist_ok=True)
    (ROOT / "app/vault.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    full = sum(1 for n in notes if "b" in n)
    print(f"{len(notes)} notes ({full} with text), {(ROOT / 'app/vault.json').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
