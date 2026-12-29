"""Builds chargers.json from a checkout of github.com/openchargemap/ocm-export (CC BY 4.0).
Usage: python3 tools/build-chargers.py <ocm-export folder> <data date>"""
import glob, json, math, sys
src, date = sys.argv[1], sys.argv[2]
ops = {o["ID"]: o["Title"] for o in json.load(open(src + "/data/referencedata.json", encoding="utf-8"))["Operators"]}
out = []
for f in glob.glob(src + "/data/AU/*.json"):
    d = json.load(open(f, encoding="utf-8"))
    if d.get("DataProviderID") != 1 or d.get("StatusTypeID") not in (0, 50, 75) or d.get("UsageTypeID") not in (None, 0, 1, 4, 5, 7):
        continue
    ccs = [c for c in d.get("Connections") or [] if c.get("ConnectionTypeID") == 33 and c.get("StatusTypeID") in (None, 0, 50, 75) and (c.get("PowerKW") or 0) >= 20]
    if not ccs:
        continue
    a = d["AddressInfo"]; op = ops.get(d.get("OperatorID"), "")
    if op.startswith("("): op = ""
    out.append([round(a["Latitude"], 5), round(a["Longitude"], 5), a["Title"].strip()[:60], (a.get("Town") or "").strip(), op.split(" (")[0],
                round(max(c["PowerKW"] for c in ccs)), sum(c.get("Quantity") or 1 for c in ccs), (d.get("DateLastStatusUpdate") or "")[:4]])
out.sort(key=lambda r: (r[7], r[6]), reverse=True)  # newest record wins where two describe one site
keep = []
for r in out:
    if not any(abs(r[0]-k[0]) < .0006 and abs(r[1]-k[1]) < .0007 and r[4] == k[4] for k in keep): keep.append(r)
keep.sort()
json.dump({"date": date, "source": "Open Charge Map contributors, CC BY 4.0", "sites": keep}, open("chargers.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(out), "->", len(keep))
