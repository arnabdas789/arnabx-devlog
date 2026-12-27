import os, urllib.request, json, datetime

user = "arnabdas789"
url = "https://" + "api.github." + f"com/users/{user}/events/public?per_page=15"
headers = {"User-Agent": "ArnabX-DevLog-Bot"}
tok = os.environ.get("GITHUB_TOKEN")
if tok: headers["Authorization"] = f"Bearer {tok}"

req = urllib.request.Request(url, headers=headers)
events = json.loads(urllib.request.urlopen(req).read().decode())

entries = []
for e in events:
    etype = e.get("type", "").replace("Event", "")
    repo = e.get("repo", {}).get("name", "")
    ts = e.get("created_at", "")[:10]
    entries.append({"date": ts, "action": etype, "repo": repo})

now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
json.dump({"updated": now, "entries": entries[:10]}, open("log.json", "w"), indent=2)

rows = "\n".join(f"| `{x['date']}` | **{x['action']}** | [{x['repo']}](https://github.com/{x['repo']}) |" for x in entries[:10])
md = f"""# 📓 ArnabX DevLog — Automated Engineering Journal

Auto-synced daily log of open-source pushes, releases, and repository milestones for **@{user}**.

⭐ **Follow & Star this repo to track my daily coding journey!** ⭐

🔗 **Live Timeline:** `https://arnabdas789.github.io/arnabx-devlog/`

### 🕒 Latest Activity ({now})
| Date | Event | Repository |
| :--- | :--- | :--- |
{rows}
"""
open("README.md", "w").write(md)
print(f"✅ Synced {len(entries[:10])} engineering events!")
