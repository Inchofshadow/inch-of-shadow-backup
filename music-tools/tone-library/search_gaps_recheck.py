"""Read-only TONE3000 re-search of the 18 pedals marked missing on 2026-12-05 (run 2026-12-16)."""
import importlib.util, time, requests
spec = importlib.util.spec_from_file_location("d", "download_chains.py"); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
H = {"Authorization": f"Bearer {d.key()}"}
Q = ["Storm distortion","Roger Mayer Voodoo","MXR Blue Box","Prescription Experience","Danelectro Fab Tone","Reuss","Pete Cornish","Roland RE-501","Ibanez DS505","ZVEX Octane","Box of Metal","Great Destroyer","Vox V810","CompTortion","Super Duper","Palisades","MXR Micro Amp","MF Drive"]
for q in Q:
    try:
        r = requests.get(f"{d.API}/tones/search", params={"query": q, "page_size": 6}, headers=H, timeout=30)
        items = r.json().get("data", [])
    except Exception as e:
        print(f"## {q}: ERROR {e}"); time.sleep(1); continue
    print(f"## {q}")
    for t in items[:5]:
        print(f"  [{t.get('id')}] {t.get('title')} | {t.get('gear')} | dl {t.get('downloads_count')} | {str(t.get('created_at'))[:10]}")
    time.sleep(0.7)
