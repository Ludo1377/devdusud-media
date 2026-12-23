#!/usr/bin/env python3
"""Publie le prochain article du dossier articles/ sur Dev.to (une fois par exécution).
Tourne sur GitHub Actions : ne dépend pas du PC. Clé : secret DEVTO_API_KEY.
État : published.json (liste des fichiers déjà publiés)."""
import json, os, re, sys, glob, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(ROOT, "published.json")
API = "https://dev.to/api/articles"
UA = "Mozilla/5.0 (DevduSud-publish/1.0)"
VALID = {"security","beginners","tutorial","tools","productivity","career","python","linux","ai","webdev","productivity","discuss"}

def parse(path):
    s = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)$", s, re.S)
    fm, body = m.group(1), m.group(2)
    title = re.search(r'^title: (.*)$', fm, re.M).group(1).strip().strip('"')
    raw = re.search(r"^tags: (.*)$", fm, re.M)
    tags = [t.strip() for t in re.split(r"[,\s]+", raw.group(1)) if t.strip() in VALID][:4] if raw else []
    tags = tags or ["discuss"]
    return title, tags, body.lstrip("\n")

def main():
    key = os.environ.get("DEVTO_API_KEY", "")
    if not key:
        print("DEVTO_API_KEY absente"); return 1
    done = json.load(open(STATE)) if os.path.exists(STATE) else []
    todo = [f for f in sorted(glob.glob(os.path.join(ROOT, "articles", "*.md"))) if os.path.basename(f) not in done]
    if not todo:
        print("rien à publier"); return 0
    f = todo[0]
    title, tags, body = parse(f)
    payload = json.dumps({"article": {"title": title, "body_markdown": body, "published": True, "tags": tags}}).encode()
    req = urllib.request.Request(API, data=payload, method="POST",
        headers={"api-key": key, "Content-Type": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        print("ERREUR HTTP", e.code, e.read()[:300]); return 2
    done.append(os.path.basename(f))
    json.dump(done, open(STATE, "w"), ensure_ascii=False, indent=1)
    print("PUBLIE", data.get("id"), data.get("url"), "| fichier", os.path.basename(f))
    return 0

if __name__ == "__main__":
    sys.exit(main())
