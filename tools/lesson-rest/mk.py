"""mk.py <group/track> <nnn>...: build lesson.md + quiz.md from src/<group>-<track>-<nnn>.md.

Source file: 'title: ...', optional '+ <url>  # note' lines, blank line, body, '=====QUIZ', quiz.
Directives: @@code f, @@out f, @@err f, @@func f name,name, @@lc number.
"""
import ast, pathlib, re, subprocess, sys, os
T = pathlib.Path(__file__).resolve().parent; W = T.parent.parent
LV = {"L0":"L0-beginner","L1":"L1-junior","L2":"L2-mid","L3":"L3-senior","L4":"L4-master"}
LANG = {"sql":"sql","py":"python","sh":"bash","js":"javascript","mjs":"javascript","cjs":"javascript","c":"c","html":"html","css":"css","java":"java","json":"json","ts":"typescript","toml":"toml","xml":"xml","yml":"yaml","yaml":"yaml","txt":"text","tsx":"tsx","jsx":"jsx","kts":"kotlin","gradle":"groovy","properties":"properties"}
RUN = {"py":["python3"],"js":["node"],"mjs":["node"],"sh":["bash"],"java":["java"]}
os.environ.update(PYTHONDONTWRITEBYTECODE="1", NO_COLOR="1")
def roadmap(track):
    rows, lv = {}, None
    for line in (W/f"roadmap/{track}.md").read_text().splitlines():
        if m := re.match(r"## (L\d)", line): lv = m[1]
        elif line.startswith("## "): lv = None
        m = re.match(r"\| *(\d{3}) *\| *`([^`]+)`[^|]*\|[^|]*\|([^|]*)\|(.*)\|$", line)
        if m and lv: rows[m[1]] = dict(slug=m[2], lv=lv, pre=m[3], src=m[4])
    return rows
def path(track, n):
    r = roadmap(track)[n]; return f"tracks/{track}/{LV[r['lv']]}/{n}-{r['slug']}"
def prereqs(track, s):
    out = []
    for m in re.finditer(r"(?:`?([a-z-]+/[a-z-]+)?#?)(\d{3})(?:\s*–\s*(\d{3}))?", s):
        t = m[1] or track
        for k in range(int(m[2]), int(m[3] or m[2])+1): out.append(path(t, f"{k:03d}"))
    return list(dict.fromkeys(out))
def make(track, n):
    r = roadmap(track)[n]; d = W/path(track, n); code = d/"code"
    head, rest = (T/"src"/f"{track.replace('/','-')}-{n}.md").read_text().split("\n\n", 1)
    body, quiz = rest.split("\n=====QUIZ\n")
    title = re.sub(r'^"(.*)"$', r"\1", head.splitlines()[0].removeprefix("title: ").strip()).replace('"', '\\"'); extra = [l[2:] for l in head.splitlines()[1:]]
    urls = re.findall(r"https?://[^\s;|)]+", r["src"])
    lc = dict(re.findall(r"\[(\d+)\]\((https?://[^)]+)\)", r["src"]))
    have = {e.split()[0] for e in extra}
    srcs = [u for u in dict.fromkeys(urls) if u not in have] + extra
    pre = prereqs(track, r["pre"])
    old = (d/"lesson.md").read_text() if (d/"lesson.md").exists() else ""
    status = "verified" if "\nstatus: verified" in old else "draft"
    for q in pre:
        if not (W/q/"lesson.md").exists(): print("  PREREQ NOT WRITTEN", q)
    fm = f'---\ntitle: "{title}"\ntrack: {track}\nlevel: {r["lv"]}\nprereqs:' + ("".join(f"\n  - {p}" for p in pre) or " []") + \
         f"\nstatus: {status}\nscene3d: null\nsources:\n" + "\n".join(f"  - {s}" for s in srcs) + "\nvideo:\n  youtube: null\n  tiktok: null\n---\n\n"
    if track == "dsa/core" and "`test_solutions.py`" not in body:
        body = body.replace("\n# Ví dụ\n", "\n# Ví dụ\n\nLời giải nằm trong `solutions.py`; `test_solutions.py` so chúng với cách vét cạn hoặc với kết quả tính tay.\nCác đoạn sai ở mục Lỗi hay gặp nằm trong `misconceptions.py`. Chạy tất cả bằng `bash code/run.sh`.\n", 1)
    used = set()
    def fence(name, t): return f"```{LANG.get(name.rsplit('.',1)[-1],'text')}\n{t.rstrip()}\n```"
    def run(name, err=False):
        x = subprocess.run(RUN[name.rsplit(".",1)[1]]+[name], cwd=code, capture_output=True, text=True, timeout=60)
        return (x.stdout + (x.stderr if err else "")).rstrip()
    def out(m):
        used.add(m[2]); stem = pathlib.Path(m[2]).with_suffix(".txt")
        e = code/"expected"/(m[2] if m[2].endswith(".txt") else stem)
        if not e.exists(): print("  NO EXPECTED", m[2]); return ""
        t = e.read_text().rstrip()
        return "```\n"+t+"\n```"
    def func(m):
        used.add(m[1]); t = (code/m[1]).read_text(); names = m[2].split(","); ls = t.splitlines()
        by = {getattr(x,"name",None): x for x in ast.parse(t).body}
        return named(m[1], fence(m[1], "\n\n\n".join("\n".join(ls[min([by[k].lineno]+[q.lineno for q in by[k].decorator_list])-1:by[k].end_lineno]) for k in names)))
    def named(name, block): return block if f"`{name}`" in body else f"`{name}`:\n\n{block}"
    def codef(m): used.add(m[1]); return named(m[1], fence(m[1], (code/m[1]).read_text()))
    body = re.sub(r"^@@func (\S+) (\S+)$", func, body, flags=re.M)
    body = re.sub(r"^@@code (\S+)$", codef, body, flags=re.M)
    body = re.sub(r"^@@(out|err) (\S+)$", out, body, flags=re.M)
    body = re.sub(r"@@lc (\d+)", lambda m: lc[m[1]], body)
    text = fm + body.strip() + "\n"
    d.mkdir(parents=True, exist_ok=True); (d/"lesson.md").write_text(text); (d/"quiz.md").write_text(quiz.strip()+"\n")
    if code.exists():
        for f in code.rglob("*"):
            rel = str(f.relative_to(code))
            if f.is_file() and "__pycache__" not in rel and not rel.startswith(("expected","node_modules","target","build",".")) and not rel.startswith("test_") and rel not in ("run.sh", "lib.sh","run_sql.py","package-lock.json","package.json","requirements.txt","pom.xml") and rel not in text and f.name not in text: print("  UNUSED", rel)
    miss = [k for k in lc if f"/{lc[k].split('/problems/')[1]}" not in body] if lc else []
    if miss: print("  NOT COVERED", miss)
    for k, slug in re.findall(r"`(\d{3})-([a-z0-9-]+)`", text+quiz):
        if roadmap(track).get(k, {}).get("slug") != slug: print("  BAD LESSON REF", k, slug)
    heads = re.findall(r"^# (.+)", re.sub(r"```.*?```","",body,flags=re.S), re.M)
    need = ["Mục tiêu","Giải thích","Ví dụ","Lỗi hay gặp","Tóm tắt"]
    if [h for h in heads if h in need] != need: print("  HEADINGS", heads)
    if re.search(r"@@|TODO|ví von", text+quiz, re.I): print("  LEFTOVER")
    if re.search(r"[\u0e00-\u0e7f\uac00-\ud7af\u3040-\u30ff\u4e00-\u9fff\u0400-\u04ff]", text+quiz): print("  STRAY SCRIPT")
    if (text.count("\n```"))%2: print("  FENCES")
    print(n, r["slug"], len(text.splitlines()), "lines")
if __name__ == "__main__":
    for n in sys.argv[2:]: make(sys.argv[1], n)
