#!/usr/bin/env python3
"""파리 메트로와 RER 노선 · 역 자료를 만든다: FranceTransit/Resources/network.json

  python3 scripts/make_network.py <routes.json>

출처: OpenStreetMap (© OpenStreetMap contributors, ODbL). Overpass API 로 받은 노선 관계:
  (relation["route"="subway"]["network"="Métro de Paris"](48.6,2.0,49.1,2.8);
   relation["route"="train"]["network"="RER"](48.3,1.4,49.5,3.4););out body;node(r);out body;
이름이 같은 역은 한 역으로 본다. 이름이 다른데 통로로 이어진 역은 아래 LINKED 에
손으로 적었다: 공식 안내와 맞는지 확인 필요.
"""
import collections, json, math, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
LINKED = [
    ["Châtelet", "Châtelet - Les Halles", "Les Halles"],
    ["Gare du Nord", "Magenta", "La Chapelle"],
    ["Saint-Lazare", "Haussmann - Saint-Lazare", "Havre - Caumartin", "Auber", "Opéra"],
    ["Saint-Michel", "Saint-Michel - Notre-Dame", "Cluny - La Sorbonne"],
    ["Champ de Mars - Tour Eiffel", "Bir-Hakeim"],
    ["Avenue Foch", "Porte Dauphine"],
    ["Neuilly - Porte Maillot", "Porte Maillot"],
    ["Pereire - Levallois", "Pereire"],
    ["Javel", "Javel - André Citroën"],
]


def key(name):
    """이름 견주기: 악센트 · 띄어쓰기 · 줄표 · 괄호 설명을 뺀다."""
    name = name.split("(")[0]
    flat = unicodedata.normalize("NFD", name)
    return "".join(c for c in flat.lower() if c.isalnum())


def meters(a, b):
    x = math.radians(b["lon"] - a["lon"]) * math.cos(math.radians(a["lat"]))
    return 6371000 * math.hypot(x, math.radians(b["lat"] - a["lat"]))


def contains(long, short):
    n = len(short)
    return any(long[i:i + n] == short for i in range(len(long) - n + 1))


def main(path):
    elements = json.loads(path.read_text(encoding="utf8"))["elements"]
    nodes = {e["id"]: e for e in elements if e["type"] == "node"}
    stations, by_name = {}, collections.defaultdict(list)

    def station(node):
        name = node.get("tags", {}).get("name")
        if not name:
            return None
        # 승강장 번호(" - Voie 2B")는 역 이름이 아니다. 줄표는 한 가지로 맞춘다
        name = re.sub(r"\s*[-–—]\s*Voie \w+$", "", name)
        name = re.sub(r"\s+[–—]\s+", " - ", name).replace("–", "-")
        name = re.sub(r"^Paris (?=Gare )", "", name)
        # 같은 이름이라도 멀리 떨어져 있으면 다른 역이다
        for sid in by_name[key(name)]:
            if meters(stations[sid]["_at"], node) < 700:
                return sid
        sid = f"{key(name)}{len(by_name[key(name)]) or ''}"
        by_name[key(name)].append(sid)
        stations[sid] = {"id": sid, "name": name.split(" (")[0], "lat": round(node["lat"], 5), "lng": round(node["lon"], 5),
                         "group": sid, "zone": None, "_at": node}
        return sid

    found = collections.defaultdict(lambda: {"color": "808080", "seqs": []})
    for rel in (e for e in elements if e["type"] == "relation"):
        tags = rel["tags"]
        rer = tags.get("route") == "train"
        line = found[("RER " if rer else "") + tags["ref"]]
        line["color"] = tags.get("colour", "#808080").lstrip("#").upper()
        line["mode"] = "rer" if rer else "metro"
        stops = []
        for m in rel["members"]:
            if m["type"] == "node" and m["role"].startswith("stop") and m["ref"] in nodes:
                sid = station(nodes[m["ref"]])
                if sid and (not stops or stops[-1] != sid):
                    stops.append(sid)
        if len(stops) > 1:
            line["seqs"].append(stops)

    def order(name):
        ref = name.replace("RER ", "")
        digits = "".join(c for c in ref if c.isdigit())
        return (name.startswith("RER"), not digits, int(digits or 0), ref)

    lines = []
    for name in sorted(found, key=order):
        kept = []
        for seq in sorted(found[name]["seqs"], key=len, reverse=True):
            # 반대 방향과 중간에서 끊는 열차는 같은 길이다
            if not any(contains(k, seq) or contains(k, seq[::-1]) for k in kept):
                kept.append(seq)
        lines.append({"id": name.replace(" ", ""), "name": name, "mode": found[name]["mode"], "color": found[name]["color"],
                      "patterns": [{"from": stations[k[0]]["name"], "to": stations[k[-1]]["name"], "via": None, "stops": k}
                                   for k in kept]})
    for names in LINKED:
        ids = [sid for n in names for sid in by_name.get(key(n), [])]
        missing = [n for n in names if not by_name.get(key(n))]
        if missing:
            print("LINKED 에 있지만 자료에 없는 이름:", missing)
        for sid in ids:
            stations[sid]["group"] = ids[0]
    used = {s for l in lines for p in l["patterns"] for s in p["stops"]}
    out = {"source": "OpenStreetMap contributors (ODbL)", "lines": lines,
           "stations": sorted(({k: v for k, v in s.items() if k != "_at"} for s in stations.values() if s["id"] in used),
                              key=lambda s: s["name"])}
    dest = ROOT / "FranceTransit/Resources/network.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(dest, "노선", len(lines), "역", len(out["stations"]), "행선지 갈래", sum(len(l["patterns"]) for l in lines))


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
