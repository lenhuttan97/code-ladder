"""build.py <src.md> <lesson dir>: expand @@code/@@out from real files and real runs."""
import pathlib, re, subprocess, sys
src, d = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
code = d/"code"; exp = code/"expected"
def run(f):
    if f.endswith(".sql"):
        a = ["python3","run_sql.py"] + (["setup.sql"] if (code/"setup.sql").exists() else []) + [f]
    else:
        a = ["python3", f]
    return subprocess.run(a, cwd=code, capture_output=True, text=True)
for f in sorted(code.glob("*.sql")) if (code/"run_sql.py").exists() else []:
    if f.name == "setup.sql": continue
    exp.mkdir(exist_ok=True)
    (exp/(f.stem+".txt")).write_text(run(f.name).stdout)
text = src.read_text()
used = set()
def sub(m):
    kind, name = m[1], m[2]; used.add(name)
    if kind == "code":
        lang = {"sql":"sql","py":"python","sh":"bash"}[name.rsplit(".",1)[1]]
        return f"```{lang}\n{(code/name).read_text().rstrip()}\n```"
    if kind == "err":
        r = run(name); return "```\n"+(r.stdout+r.stderr).rstrip()+"\n```"
    return "```\n"+run(name).stdout.rstrip()+"\n```"
def func(m):
    import ast
    used.add(m[1]); t=(code/m[1]).read_text(); names=m[2].split(",")
    nodes=[n for n in ast.parse(t).body if getattr(n,"name",None) in names]
    assert len(nodes)==len(names), names
    ls=t.splitlines()
    parts=["\n".join(ls[min([n.lineno]+[d.lineno for d in n.decorator_list])-1:n.end_lineno]) for n in nodes]
    return "```python\n"+"\n\n\n".join(parts)+"\n```"
text = re.sub(r"^@@func (\S+) (\S+)$", func, text, flags=re.M)
text = re.sub(r"^@@(code|out|err) (\S+)$", sub, text, flags=re.M)
(d/"lesson.md").write_text(text)
for f in code.glob("*"):
    if f.is_file() and f.name not in ("run.sh","run_sql.py") and f.name not in text: print("UNUSED", f.name)
print(d.name, len(text.splitlines()), "lines")
