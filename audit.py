import csv
from decimal import Decimal
for year,gross,net,loan,official in [('2026',45528278000,44969599800,1085339000,'44969.6'),('2027',46547214900,45913672800,1383469000,'45913.7')]:
 with open('raw',encoding='utf-8-sig') as source:
  rows=[r for r in csv.DictReader(source,delimiter=';') if r['Jahr']==year and r['BetragTyp']=='Soll' and r['Titelart']=='Ausgabetitel']
 assert sum(int(r['Betrag']) for r in rows)==gross
 kept=[r for r in rows if r['Titel'][:2] not in ('59','91','96','98')]
 assert sum(int(r['Betrag']) for r in kept)==net
 assert round(Decimal(net)/1000000,1)==Decimal(official)
 found=[r for r in kept if r['Titel']=='86341']
 assert len(found)==1
 r=found[0]
 assert [r[k] for k in ('Bereich','Kapitel','Funktion','Titelbezeichnung','Betrag')]==['30','1295','411','Darlehen für die Wohnungsbauförderung',str(loan)]
 print(year,r['ID'],loan,net,100*loan/net)
 if year=='2026': base,previous=net,loan
 else:
  assert (loan-previous,net-base)==(298130000,944073000)
  print(100*(loan-previous)/(net-base))
with open('raw',encoding='utf-8-sig') as source:
 evidence=[tuple(r[k] for k in ('ID','Einzelplan','Kapitel','Titel','Jahr','Betrag')) for r in csv.DictReader(source,delimiter=';') if r['Titel'] in ('57500','86341') and r['BetragTyp']=='Soll' and r['Bereich']=='30']
assert evidence==[tuple(s.split()) for s in ['5499 12 1295 86341 2026 1085339000','6935 29 2902 57500 2026 1337353000','29078 12 1295 86341 2027 1383469000','30514 29 2902 57500 2027 1567365000']]
