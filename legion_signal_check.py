#!/usr/bin/env python3
"""Legion free signal checker POC: runs on schedule (GitHub Actions/Oracle cron),
checks clock windows, notifies via ntfy.sh (free, no Telegram/Discord) + email stub.
State in state.json to avoid duplicate alerts. Data feed hook: Yahoo GC=F / Dukascopy."""
import json, os, sys, urllib.request
from datetime import datetime, timezone
STATE="state.json"
def load():
    try: return json.load(open(STATE))
    except: return {"sent":[]}
def save(s): json.dump(s,open(STATE,"w"),indent=1)
def notify(title,msg):
    topic=os.environ.get("NTFY_TOPIC","")
    if topic:
        req=urllib.request.Request(f"https://ntfy.sh/{topic}",data=msg.encode(),
            headers={"Title":title,"Priority":"high","Tags":"chart_with_upwards_trend"})
        urllib.request.urlopen(req,timeout=15)
    print(f"NOTIFY: {title} | {msg}")
def main():
    now=datetime.now(timezone.utc); s=load(); key=now.strftime("%Y-%m-%d-%H")
    # Night Hunter window 22:00 UTC; London checks 08-16 UTC hourly
    if now.hour==22 and f"night-{key}" not in s["sent"]:
        notify("Legion Night Hunter","22:00 UTC window: check Night long leg, spread/swap, era-guard fields.")
        s["sent"].append(f"night-{key}")
    if 8<=now.hour<16 and f"london-{key}" not in s["sent"]:
        print(f"London check {now.isoformat()} - engine hook here (beast-app signal scan)")
        s["sent"].append(f"london-{key}")
    s["sent"]=s["sent"][-200:]; save(s); print("ok",now.isoformat())
if __name__=="__main__": main()
