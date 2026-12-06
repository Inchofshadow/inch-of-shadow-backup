"""Booking people list (2026-11-30, from scratch, people first).
Sources (local only): IG DM inboxes (all exports), IG followers/following (HikerAPI pull 11-03),
SI enriched_contacts.json, booking_targets.json (Amir's own list), outreach-batches.json (cards).
Output: people.json next to this file."""
import json, glob, os, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda p: json.load(open(os.path.join(ROOT, p)))
def fix(s):
    try: return s.encode('latin1').decode('utf8')
    except Exception: return s
# 1. DM threads
dm = {}
for f in glob.glob(ROOT + '/data/instagram-inch_of_shadow-*/your_instagram_activity/messages/inbox/*/message_1.json'):
    h = re.sub(r'_\d+$', '', os.path.basename(os.path.dirname(f))).lower()
    try: d = json.load(open(f))
    except Exception: continue
    parts = [fix(p.get('name', '')) for p in d.get('participants', [])]
    msgs = d.get('messages', [])
    me = sum(1 for m in msgs if fix(m.get('sender_name', '')) in ('Inch of Shadow', 'inch_of_shadow', 'Amir Miller'))
    them = len(msgs) - me
    last = max((m.get('timestamp_ms', 0) for m in msgs), default=0)
    hebrew = any(re.search(r'[\u0590-\u05FF]', fix(m.get('content') or '')) for m in msgs)
    cur = dm.get(h)
    if not cur or len(msgs) > cur['msgs']:
        dm[h] = {'msgs': len(msgs), 'from_you': me, 'from_them': them, 'last_ms': last, 'hebrew': hebrew, 'names': [p for p in parts if p not in ('Inch of Shadow', 'Amir Miller')]}
# 2. follows
ol = J('plans/outreach-page/dj07-own-lists-2026-11-03.json')
fers = {u['username'].lower(): u for u in ol['followers']}
fing = {u['username'].lower(): u for u in ol['following']}
# 2b. accounts saved before the IG unfollow sweep (he may no longer follow them)
saved = {a['username'].lower(): a for a in J('plans/ig-follow-contacts-2026-11.json')['accounts']}
# match DM folder keys (derived from names, not always the handle) to handles
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
pool = set(fers) | set(fing) | set(saved)
byname = {norm((fers.get(h) or fing.get(h) or saved.get(h) or {}).get('full_name') or ''): h for h in pool}
dm2 = {}; dm_all = {}
for k, v in dm.items():
    h = k if k in pool else None
    if not h:
        for cand in pool:
            nc, nk = norm(cand), norm(k)
            if len(nk) >= 5 and (nc == nk or nc.startswith(nk) or nk.startswith(nc) and len(nc) >= 5):
                h = cand; break
    if not h:
        for n in v['names']:
            if norm(n) and norm(n) in byname: h = byname[norm(n)]; break
    h = h or k
    if h not in dm2 or v['msgs'] > dm2[h]['msgs']: dm2[h] = v
    if v.get('hebrew'): dm_all[h] = {'hebrew': True}
dm = dm2
# 3. SI
si = {}
for c in J('scene_intelligence/enriched_contacts.json'):
    m = re.search(r'instagram\.com/(?:_u/)?([\w.]+)', str(c.get('url') or ''))
    if m: si[m.group(1).lower()] = c
# 4. cards: handles + organisers
card_of = collections.defaultdict(list); club_people = []
b = J('plans/outreach-batches.json')
for bt in b['batches']:
    for c in bt.get('contacts') or bt.get('cards') or []:
        for ch in c.get('channels', []):
            if ch.get('type') == 'ig':
                card_of[str(ch.get('value')).lstrip('@').lower()].append((c['name'], ch.get('owner')))
        for o in c.get('organisers') or []:
            club_people.append({'person': o['name'], 'club': c['name'], 'role': o.get('role'), 'proof': o.get('proof'), 'source': 'card research'})
# 5. Amir's own list
bt = J('scene_intelligence/booking_targets.json')
own = []
for t in bt['targets']:
    if t.get('contact_name'):
        own.append({'person': t['contact_name'], 'club': t['name'], 'role': 'contact on your list', 'email': ', '.join(x for x in [t.get('email'), t.get('email_alt')] if x), 'source': 'your list (08-13)'})
notes = bt.get('amir_notes_2026-08-13', {})
SCENE = {'dj', 'promoter', 'personal', 'venue', 'collective/event', 'agency', 'radio'}
people = []
for h in set(dm) | set(fers) | set(fing) | set(card_of) | set(saved):
    s = si.get(h, {}); d = dm.get(h)
    two_way = bool(d and d['from_you'] and d['from_them'])
    cat = s.get('category') or saved.get(h, {}).get('si_category')
    if not (cat in SCENE or h in card_of): continue
    if any(v.get('hebrew') for k, v in dm_all.items() if k == h): continue  # Amir 11-30: cut everyone with Hebrew DMs
    if not (two_way or h in card_of or (h in fers and h in fing)): continue
    is_club = cat in ('venue',) or (not cat and h in card_of) or any(o in ('crew', 'venue', 'outlet') for _, o in card_of.get(h, []))
    if is_club: continue  # Amir 11-30: club/crew accounts are not people; they live in the clubs section
    if not (two_way or (h in fers and h in fing)): continue
    people.append({
        'handle': h, 'name': (fers.get(h) or fing.get(h) or saved.get(h) or {}).get('full_name') or s.get('name') or (d['names'][0] if d and d['names'] else ''),
        'si_category': cat, 'city': s.get('location') or s.get('soundcloud_city') or '',
        'dm': d and {k: d[k] for k in ('msgs', 'from_you', 'from_them')}, 'dm_last': d and d['last_ms'],
        'two_way_dm': two_way, 'follows_you': h in fers, 'you_follow': h in fing,
        'on_cards': [x[0] for x in card_of.get(h, [])], 'unfollowed_in_sweep': saved.get(h, {}).get('choice') == 'unfollow',
        'emails': saved.get(h, {}).get('emails') or [],
    })
out = {'built': '2026-11-30', 'network_people': sorted(people, key=lambda p: (not p['two_way_dm'], -(p['dm'] or {}).get('msgs', 0) if p['dm'] else 0)),
       'club_people_cards': club_people, 'your_list_contacts': own, 'your_list_notes': notes}
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'people.json'), 'w'), ensure_ascii=False, indent=1)
np = out['network_people']
print('network people', len(np), 'two-way DM', sum(p['two_way_dm'] for p in np), 'mutual', sum(p['follows_you'] and p['you_follow'] for p in np), 'on cards', sum(bool(p['on_cards']) for p in np))
print(collections.Counter(p['si_category'] for p in np))
print('club people (cards)', len(club_people), '| your list contacts', len(own))
