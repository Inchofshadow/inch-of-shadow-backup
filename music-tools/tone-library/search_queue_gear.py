"""Read-only TONE3000 search for the 2026-12-11 queue gear. Prints top hits per query."""
import importlib.util, time, requests, sys
spec = importlib.util.spec_from_file_location("d", "download_chains.py"); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
H = {"Authorization": f"Bearer {d.key()}"}
Q = ["Roland JC-120","Fender Twin Reverb","Fender Deluxe Reverb","Grampian 636","Soundgas","Hot Rod Deville","Fender Deville","Rivera Venus","Vox AC30","Hiwatt Custom 50","Fender Vibrolux","Marshall 9001","Marshall 9004","Gallien Krueger preamp","Super Reverb","Turbo Rat","Marshall Super Lead 1968","Peavey Roadmaster","DOD fuzz","GMI 33F6","Pork Loin","Univox Super Fuzz","Bad Cat","Silvertone Twin Twelve","Fender Deluxe tweed","Strymon Sunset","Keeley Loomer","Fulltone OCD","Gray Channel","Boss OD-200","White Light overdrive","Murder One","Ampeg V-4B","Gretsch","Marshall JVM410","Synergy","Pro Reverb","Fender Princeton","Big Muff","Alesis Microverb"]
for q in Q:
    try:
        r = requests.get(f"{d.API}/tones/search", params={"query": q, "page_size": 5}, headers=H, timeout=30)
        data = r.json()
        items = data.get("data") or data.get("tones") or data if isinstance(data, list) else data.get("data", [])
    except Exception as e:
        print(f"## {q}: ERROR {e}"); time.sleep(1); continue
    print(f"## {q}")
    for t in (items or [])[:5]:
        print(f"  [{t.get('id')}] {t.get('title')} | {t.get('gear')} | dl {t.get('downloads_count')} | img {'y' if t.get('images') else 'n'}")
    time.sleep(0.7)
