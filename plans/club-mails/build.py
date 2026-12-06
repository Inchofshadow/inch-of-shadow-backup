"""Build the club-mails notes page (index.html) from the email-clubs cards."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
d = json.load(open(ROOT / 'plans/outreach-batches.json'))
FLAG = {
 'Sisyphos': ["Have you been to Sisyphos?", "OK to say 'friends from Dada collective have played your floor'? It rests on In Between, his name is not used."],
 'Renate': ["Have you been to Renate?"],
 'Kater Blau': ["Have you been to Kater? The Bucht line comes from your Feb 2025 DM to Franz Scala."],
 'Tresor New Faces': ["Have you been to Tresor?"],
 'Der Weisse Hase': ["Have you been to the Hase?", "Oct to Dec was techno only, weak fit. Send or hold?"],
}
mails = []
for b in d['batches']:
    if b['id'] != 'email-clubs': continue
    for c in b['contacts']:
        dr = c['draft']
        mails.append({'id': re.sub(r'[^a-z0-9]+', '-', c['name'].lower()).strip('-'),
                      'name': c['name'], 'to': dr['to'], 'subject': dr['subject'],
                      'body': dr['body'], 'version': dr['version'], 'flags': FLAG.get(c['name'], [])})
html = (pathlib.Path(__file__).parent / 'template.html').read_text()
html = html.replace('/*DATA*/[]', json.dumps(mails, ensure_ascii=False).replace('<', '\\u003c'))
(pathlib.Path(__file__).parent / 'index.html').write_text(html)
print(len(mails), 'mails')
