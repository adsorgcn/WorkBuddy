#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Keep experts/ilang-dsh mirrors in step with adsorgcn/DeepSeekHarness.
Reads experts/ilang-dsh/SOURCE.json, fetches each upstream file (GitHub raw first, Gitee raw second),
strips the upstream frontmatter, compares the body hash; when it changed, rewrites the mirror file
(our frontmatter and mirror header kept up to the marker line, body replaced verbatim) and updates SOURCE.json.
Standard library only. Usage: python scripts/sync_dsh.py [--check]   (--check: report, change nothing)"""
import hashlib, io, json, os, re, sys, urllib.request, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, "experts", "ilang-dsh")
SRC = os.path.join(EXP, "SOURCE.json")
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ilang-workbuddy-sync"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8").replace("\r\n", "\n")
def main():
    check = "--check" in sys.argv
    src = json.load(io.open(SRC, encoding="utf-8"))
    changed = False
    for m in src["mirrors"]:
        text = None
        for base in src["raw"]:
            try: text = fetch(base + m["upstream"]); break
            except Exception as e: print("warn", base, e)
        if text is None: print("FAIL cannot fetch", m["upstream"]); sys.exit(1)
        fm = re.match(r"---\n.*?\n---\n", text, re.S)
        body = text[fm.end():] if fm else text
        sha = hashlib.sha256(body.encode("utf-8")).hexdigest()
        upv = re.search(r"^version: (.*)$", fm.group(0), re.M).group(1) if fm else ""
        if sha == m["body_sha256"]: print("same", m["upstream"], sha[:12]); continue
        print("changed", m["upstream"], m["body_sha256"][:12], "->", sha[:12], "upstream_version", upv)
        if check: changed = True; continue
        here = os.path.join(EXP, m["here"]); cur = io.open(here, encoding="utf-8", newline="").read()
        head, _, _ = cur.partition(m["marker"])
        head = re.sub(r"body_sha256:[0-9a-f]{64}", "body_sha256:" + sha, head)
        head = re.sub(r"upstream_version:[^,}]*", "upstream_version:" + upv, head)
        io.open(here, "w", encoding="utf-8", newline="").write(head + m["marker"] + "\n" + body)
        m["body_sha256"] = sha; m["upstream_version"] = upv; changed = True
    if changed and not check:
        src["fetched_at"] = datetime.date.today().isoformat()
        try:
            j = json.loads(fetch("https://api.github.com/repos/adsorgcn/DeepSeekHarness/commits/main"))
            src["commit"] = j["sha"]
        except Exception as e: print("warn commit lookup", e)
        io.open(SRC, "w", encoding="utf-8", newline="\n").write(json.dumps(src, ensure_ascii=False, indent=2) + "\n")
        print("SOURCE.json updated; now update the commit/tag in skills/mem-forever/SKILL.md @MIRROR by hand if they changed")
    sys.exit(1 if (changed and check) else 0)
if __name__ == "__main__": main()
