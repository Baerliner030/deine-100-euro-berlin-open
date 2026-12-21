import csv, json, hashlib, pathlib, urllib.request
P=pathlib.Path
url='https://www.berlin.de/sen/finanzen/service/daten/260223_doppelhaushalt_2026_2027.csv'
if not P('raw').exists(): urllib.request.urlretrieve(url,'raw')
assert hashlib.sha256(P('raw').read_bytes()).hexdigest()=='ea569bd231ba64605df048fb9b2ce9b0bd028209ea24fff4a80c7ae07cf3726f'
groups={}
seen=set()
excluded={'59':[0,0],'91':[0,0],'96':[0,0],'98':[0,0]}
for r in csv.DictReader(open('raw',encoding='utf-8-sig'),delimiter=';'):
 if r['Titelart']!='Ausgabetitel' or r['BetragTyp']!='Soll':continue
 key=tuple(r[k] for k in ('Jahr','Bereich','Kapitel','Titel'))
 assert key not in seen,key
 seen.add(key)
 i=int(r['Jahr'])-2026
 n=int(r['Betrag'])
 if r['Obergruppe'] in excluded:
  excluded[r['Obergruppe']][i]+=n
  continue
 g=groups.setdefault(r['Hauptfunktion'],[r['Hauptfunktionsbezeichnung'],{}])
 f=g[1].setdefault(r['Oberfunktion'],[r['Oberfunktionsbezeichnung'],0,0])
 f[1+i]+=n
assert len(seen)==36135
for i,t in enumerate([45528278000,46547214900]):
 assert sum(f[i+1] for g in groups.values() for f in g[1].values())+sum(v[i] for v in excluded.values())==t
data=json.dumps([groups,excluded],ensure_ascii=False,sort_keys=True).replace('<','\\u003c')
examples={}
for r in csv.DictReader(open('raw',encoding='utf-8-sig'),delimiter=';'):
 if r['Titelart']!='Ausgabetitel' or r['BetragTyp']!='Soll' or r['Obergruppe'] in excluded:continue
 key=tuple(r[k] for k in ('Bereich','Einzelplan','Kapitel','Titel','Titelbezeichnung'))
 examples.setdefault(r['Hauptfunktion'],{}).setdefault(key,{})[r['Jahr']]=[int(r['Betrag']),r['ID']]
selected={}
for k,rows in examples.items():
 if k in ('4','8'):continue
 key,v=max(((key,v) for key,v in rows.items() if len(v)==2),key=lambda pair:sum(n for n,_ in pair[1].values()))
 selected[k]=[*key,v['2026'],v['2027']]
html=P('template.html').read_text().replace('@@DATA@@',data).replace('@@EX@@',json.dumps(selected).replace('<',r'\u003c'))
P('index.html').write_text(html, encoding='utf-8')
