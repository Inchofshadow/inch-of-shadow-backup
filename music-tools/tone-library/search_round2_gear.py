"""Read-only TONE3000 search for the 2026-12-11 last round. Prints top hits per query."""
import importlib.util, time, requests
spec = importlib.util.spec_from_file_location("d", "download_chains.py"); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
H = {"Authorization": f"Bearer {d.key()}"}
Q = ["Keeley D&M Drive","Fuzz Face","Supro Black Magick","Selmer Zodiac","Orange Rocker 32","Tiny Terror","Wampler Euphoria","Vox AC15","Boss Katana","Moose Electronics","Battlehammer","Death By Audio Fuzz War","Boss JB-2","Angry Driver","ZVEX Fuzz Factory","Expandora","Hiwatt DR103","Fender Champ","Fender Bassman 59","Way Huge Swollen Pickle","Marshall Reflector","EHX Soul Food","Nano Big Muff"]
for q in Q:
    try:
        r = requests.get(f"{d.API}/tones/search", params={"query": q, "page_size": 5}, headers=H, timeout=30)
        items = r.json().get("data", [])
    except Exception as e:
        print(f"## {q}: ERROR {e}"); time.sleep(1); continue
    print(f"## {q}")
    for t in items[:4]:
        print(f"  [{t.get('id')}] {t.get('title')} | {t.get('gear')} | dl {t.get('downloads_count')} | img {'y' if t.get('images') else 'n'}")
    time.sleep(0.7)
