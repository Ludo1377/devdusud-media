#!/usr/bin/env python3
"""Publie le prochain message de bluesky/posts.json sur @devdusud (un par exécution).
Tourne sur GitHub Actions. Secrets : BSKY_HANDLE, BSKY_APP_PASSWORD (mot de passe d'application).
État : bluesky/state.json (index déjà publiés)."""
import json, os, sys, urllib.request, urllib.error, datetime
ROOT = os.path.dirname(os.path.abspath(__file__))
POSTS = os.path.join(ROOT, "bluesky", "posts.json")
STATE = os.path.join(ROOT, "bluesky", "state.json")
PDS = "https://bsky.social/xrpc"

def call(path, body=None, token=None):
    data = json.dumps(body).encode() if body is not None else None
    h = {"Content-Type": "application/json", "User-Agent": "DevduSud-publish/1.0"}
    if token: h["Authorization"] = "Bearer " + token
    req = urllib.request.Request(PDS + path, data=data, headers=h, method="POST" if body is not None else "GET")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)

def main():
    handle = os.environ.get("BSKY_HANDLE", ""); pw = os.environ.get("BSKY_APP_PASSWORD", "")
    if not handle or not pw:
        print("secrets BSKY_HANDLE / BSKY_APP_PASSWORD absents"); return 1
    posts = json.load(open(POSTS, encoding="utf-8"))["posts"]
    state = json.load(open(STATE))
    done = set(state.get("published", []))
    nxt = next((i for i in range(len(posts)) if i not in done), None)
    if nxt is None:
        print("file vide : rien à publier"); return 0
    try:
        sess = call("/com.atproto.server.createSession", {"identifier": handle, "password": pw})
    except urllib.error.HTTPError as e:
        print("ERREUR session", e.code, e.read()[:200]); return 2
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    rec = {"$type": "app.bsky.feed.post", "text": posts[nxt], "createdAt": now}
    try:
        res = call("/com.atproto.repo.createRecord",
                   {"repo": sess["did"], "collection": "app.bsky.feed.post", "record": rec},
                   token=sess["accessJwt"])
    except urllib.error.HTTPError as e:
        print("ERREUR publication", e.code, e.read()[:200]); return 3
    done.add(nxt)
    state["published"] = sorted(done)
    json.dump(state, open(STATE, "w"), indent=1)
    print("PUBLIE index", nxt, res.get("uri"))
    return 0

if __name__ == "__main__":
    sys.exit(main())
