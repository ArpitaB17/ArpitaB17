import json, os, urllib.request
q = '{user(login:"ArpitaB17"){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount weekday}}}}}}'
req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                             {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"]})
weeks = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
colors = ["#1e1233", "#4c1d95", "#7c3aed", "#c084fc", "#f97316"]
cells = ""
for x, w in enumerate(weeks):
    for d in w["contributionDays"]:
        c = colors[min(d["contributionCount"], 4)]
        cells += f'<rect x="{26 + x * 16}" y="{56 + d["weekday"] * 16}" width="12" height="12" rx="3" fill="{c}"/>'
ghost = ('<g><path d="M-13 14V-3C-13-22 13-22 13-3V14L7 9L3 14L-3 9L-7 14Z" fill="#f5f0ff"/>'
         '<circle cx="-5" cy="-4" r="3"/><circle cx="5" cy="-4" r="3"/><circle cy="4" r="2.5"/>'
         '<animateMotion dur="18s" repeatCount="indefinite" path="M30 75C180 40 240 170 420 100S650 40 860 120C650 180 250 60 30 75"/></g>')
os.makedirs("dist", exist_ok=True)
open("dist/ghost.svg", "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 190" width="900">'
    '<rect width="900" height="190" rx="12" fill="#0d0718"/><text x="26" y="34" fill="#ddd6fe" font-family="Georgia,serif" font-size="16">Haunting my contributions</text>'
    + cells + ghost + "</svg>")
