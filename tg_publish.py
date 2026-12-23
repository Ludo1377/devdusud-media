#!/usr/bin/env python3
"""Publie le prochain message de telegram/posts.json dans le canal public (un par exécution).
Secrets : TELEGRAM_BOT_TOKEN (bot dédié), TELEGRAM_CHAT_ID (@nom_du_canal ou -100...).
Sans secrets : sortie propre, rien n'est publié. --dry : affiche le message sans l'envoyer."""
import json, os, sys, urllib.request, urllib.parse, urllib.error
ROOT = os.path.dirname(os.path.abspath(__file__))
POSTS = os.path.join(ROOT, "telegram", "posts.json")
STATE = os.path.join(ROOT, "telegram", "state.json")

def main():
    dry = "--dry" in sys.argv
    tok = os.environ.get("TELEGRAM_BOT_TOKEN", ""); chat = os.environ.get("TELEGRAM_CHAT_ID", "")
    posts = json.load(open(POSTS, encoding="utf-8"))["posts"]
    state = json.load(open(STATE)); done = set(state.get("published", []))
    nxt = next((i for i in range(len(posts)) if i not in done), None)
    if nxt is None:
        print("file vide"); return 0
    if dry:
        print("[dry] index", nxt, "\n" + posts[nxt]); return 0
    if not tok or not chat:
        print("secrets TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID absents : rien publié"); return 0
    data = urllib.parse.urlencode({"chat_id": chat, "text": posts[nxt]}).encode()
    try:
        with urllib.request.urlopen(f"https://api.telegram.org/bot{tok}/sendMessage", data=data, timeout=60) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        print("ERREUR Telegram", e.code, e.read()[:200]); return 2
    if not res.get("ok"):
        print("ERREUR", res); return 3
    done.add(nxt); state["published"] = sorted(done)
    json.dump(state, open(STATE, "w"), indent=1)
    print("PUBLIE index", nxt, "message", res["result"]["message_id"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
