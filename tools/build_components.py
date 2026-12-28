"""Build data/components.js (the catalogue of components) from data/components/*.md.

    python tools/build_components.py      # then tools/build_bank.py stamps the cache versions

One Markdown file per group, in the order of the file names. Format:

    # group | English title | Greek title
    One intro line: English || Ελληνικά
    words: battery; batteries             optional: general words that link to the whole group

    ## id | English name | Greek name
    lesson: L05, L06                      lessons where it is taught (first = main one)
    words: relay; induc* motor; L14=Mica  how the notes write it. These become links in the lessons and the going-deeper pages
                                          (* = any ending, plural s is automatic, L14=Mica counts only in L14, exactly as written)
    abbr: NiCad                           the acronym in the glossary that means this component
    photo: File name.jpg ; author ; licence ; caption EN || caption EL     (a file of Wikimedia Commons; caption optional)
    diagram: l05/dry-cell.png ; caption EN || caption EL                   (a figure of the notes, in assets/img)
    wiki: English Wikipedia title         elwiki: Greek title, if there is an article
    what / how / spot / use / care: English || Ελληνικά
    fun: English || Ελληνικά              shown as "Extra, not in the notes"
    num: label EN || label EL || value    (optional 4th part: the value in Greek)
    rel: other-id, other-id

Photos are not copied into the repo: the page loads them from Wikimedia Commons and credits the author.
The first photo or diagram of a component is also its picture in the catalogue.
"""
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "components"
OUT = ROOT / "data" / "components.js"
TEXTS = ("what", "how", "spot", "use", "care", "fun")


class ComponentsBuilder:
    def __init__(self):
        self.groups, self.items, self.errors = [], [], []
        src = (ROOT / "data" / "lessons.js").read_text(encoding="utf-8")
        self.lessons = {l["id"] for l in json.loads(src.split("=", 1)[1].strip().rstrip(";"))["lessons"]}

    @staticmethod
    def pair(s):
        en, _, el = s.partition(" || ")
        return {"en": en.strip(), "el": (el or en).strip()}

    def media(self, key, value):
        parts = [p.strip() for p in value.split(" ; ")]
        if key == "diagram":
            if not (ROOT / "assets" / "img" / parts[0]).exists():
                self.errors.append(f"missing figure assets/img/{parts[0]}")
            m, cap = {"img": f"assets/img/{parts[0]}"}, parts[1:]
        else:
            # Commons stores a file in a folder named after the MD5 of its name: h/hh
            h = hashlib.md5(parts[0].replace(" ", "_").encode("utf-8")).hexdigest()
            m, cap = {"file": parts[0], "dir": f"{h[0]}/{h[:2]}", "by": parts[1], "lic": parts[2]}, parts[3:]
        if cap:
            m["cap"] = self.pair(cap[0])
        return m

    def parse(self, path):
        item = group = None
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            if line.startswith("## "):
                cid, en, el = (p.strip() for p in line[3:].split(" | "))
                item = {"id": cid, "g": group["id"], "name": {"en": en, "el": el}, "lessons": [], "media": [], "num": [], "rel": []}
                self.items.append(item)
            elif line.startswith("# "):
                gid, en, el = (p.strip() for p in line[2:].split(" | "))
                group = {"id": gid, "title": {"en": en, "el": el}}
                self.groups.append(group)
            elif item is None and line.startswith("words: "):
                group["words"] = [w.strip() for w in line[7:].split(";")]
            elif item is None:
                group["intro"] = self.pair(line)
            else:
                key, _, value = line.partition(": ")
                if key in TEXTS:
                    if " || " not in value:
                        self.errors.append(f"{path.name}:{n} no Greek text")
                    item[key] = self.pair(value)
                elif key in ("photo", "diagram"):
                    item["media"].append(self.media(key, value))
                elif key == "num":
                    p = [x.strip() for x in value.split(" || ")]
                    item["num"].append({"k": {"en": p[0], "el": p[1]}, "v": {"en": p[2], "el": p[-1]}})
                elif key == "words":
                    item["words"] = [w.strip() for w in value.split(";")]
                elif key in ("wiki", "elwiki", "abbr"):
                    item[key] = value
                elif key in ("lesson", "rel"):
                    item["lessons" if key == "lesson" else "rel"] = [x.strip() for x in value.split(",")]
                else:
                    self.errors.append(f"{path.name}:{n} unknown key '{key}'")

    def check(self):
        ids = [i["id"] for i in self.items]
        self.errors += [f"duplicate id {i}" for i in {i for i in ids if ids.count(i) > 1}]
        for i in self.items:
            miss = [k for k in (*TEXTS, "words", "media", "num", "wiki", "lessons") if not i.get(k)]
            if miss:
                self.errors.append(f"{i['id']}: missing {miss}")
            self.errors += [f"{i['id']}: unknown related '{r}'" for r in i["rel"] if r not in ids]
            self.errors += [f"{i['id']}: unknown lesson '{l}'" for l in i["lessons"] if l not in self.lessons]
        if self.errors:
            raise SystemExit("\n".join(self.errors))

    @staticmethod
    def pattern(word):
        """Same rule as Components.rule() in assets/core.js."""
        p = re.sub(r"(?:\\-|[-–]|\\ | )", r"[-–\\s]", re.escape(word)).replace(r"\*", r"[^\W\d_]*")
        return p if word.endswith("*") else p + "s?"

    def find_uses(self):
        """seen = every lesson and going-deeper page that mentions the component."""
        clean = lambda s: re.sub(r"<[^>]+>", " ", s).replace("**", "")
        read = lambda *ps: "\n".join(clean(p.read_text(encoding="utf-8")) for p in ps if p.exists())
        lessons = {p.stem: read(p) for p in sorted((ROOT / "lessons").glob("L*.md"))}
        deep = {p.stem: read(p, ROOT / "deep" / "en" / p.name) for p in sorted((ROOT / "deep").glob("*.md"))}
        for i in self.items:
            free = [w for w in i["words"] if not re.match(r"L\d\d=", w)]
            rx = re.compile(r"(?<!\w)(?:" + "|".join(self.pattern(w) for w in free) + r")(?!\w)", re.I)
            ab = re.compile(rf"(?<!\w){re.escape(i['abbr'])}(?!\w)") if i.get("abbr") else None
            hit = lambda t: bool(rx.search(t) or (ab and ab.search(t)))
            i["seen"] = {"lessons": [k for k, t in lessons.items() if hit(t) or k in i["lessons"]],
                         "deep": [k for k, t in deep.items() if hit(t)]}

    def build(self):
        for f in sorted(SRC.glob("*.md")):
            self.parse(f)
        self.check()
        self.find_uses()
        OUT.write_text("// Generated by tools/build_components.py from data/components/*.md. Edit those files, not this one.\n"
                       "window.M3_COMPONENTS = " + json.dumps({"groups": self.groups, "items": self.items}, ensure_ascii=False, indent=1)
                       + ";\n", encoding="utf-8")
        print(f"components: {len(self.items)} in {len(self.groups)} groups")


if __name__ == "__main__":
    ComponentsBuilder().build()
