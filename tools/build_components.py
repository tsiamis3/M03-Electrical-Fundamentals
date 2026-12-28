"""Build data/components.js (the catalogue of components) from data/components/*.md.

    python tools/build_components.py      # then tools/build_bank.py stamps the cache versions

One Markdown file per group, in the order of the file names. Format:

    # group | English title | Greek title
    One intro line: English || Ελληνικά

    ## id | English name | Greek name
    lesson: L05, L06                      lessons where it is taught (first = main one)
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
                elif key in ("wiki", "elwiki"):
                    item[key] = value
                elif key in ("lesson", "rel"):
                    item["lessons" if key == "lesson" else "rel"] = [x.strip() for x in value.split(",")]
                else:
                    self.errors.append(f"{path.name}:{n} unknown key '{key}'")

    def check(self):
        ids = [i["id"] for i in self.items]
        self.errors += [f"duplicate id {i}" for i in {i for i in ids if ids.count(i) > 1}]
        for i in self.items:
            miss = [k for k in (*TEXTS, "media", "num", "wiki", "lessons") if not i.get(k)]
            if miss:
                self.errors.append(f"{i['id']}: missing {miss}")
            self.errors += [f"{i['id']}: unknown related '{r}'" for r in i["rel"] if r not in ids]
            self.errors += [f"{i['id']}: unknown lesson '{l}'" for l in i["lessons"] if l not in self.lessons]
        if self.errors:
            raise SystemExit("\n".join(self.errors))

    def build(self):
        for f in sorted(SRC.glob("*.md")):
            self.parse(f)
        self.check()
        OUT.write_text("// Generated by tools/build_components.py from data/components/*.md. Edit those files, not this one.\n"
                       "window.M3_COMPONENTS = " + json.dumps({"groups": self.groups, "items": self.items}, ensure_ascii=False, indent=1)
                       + ";\n", encoding="utf-8")
        print(f"components: {len(self.items)} in {len(self.groups)} groups")


if __name__ == "__main__":
    ComponentsBuilder().build()
