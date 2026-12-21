from playwright.sync_api import sync_playwright
from pathlib import Path
import os,tempfile,json
file=Path(os.getenv('ENTRY','index.html')).resolve()
import csv,re
if Path('raw').exists():
 with open('raw',encoding='utf-8-sig') as f:
  source={r['ID']:r for r in csv.DictReader(f,delimiter=';')}
else: source={}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
 for w in [320,390,1280]:
  p=b.new_page(viewport={'width':w,'height':568 if w==320 else 800},has_touch=w<500,is_mobile=w<500,reduced_motion='reduce')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(os.environ.get('DEMO_URL',file.as_uri()))
  p.evaluate('document.fonts.ready')
  p.set_default_timeout(2000)
  def press(sel):
   l=p.locator(sel)
   if w<500:l.tap()
   else:
    l.focus()
    p.keyboard.press('Enter')
  box=p.locator('.go').bounding_box()
  print(w,box['y']+box['height'])
  assert box['y']+box['height']<=p.viewport_size['height']
  assert '27,22' not in p.locator('body').aria_snapshot()
  p.fill('#tip','13.32')
  press('#browse')
  assert p.is_visible('#app') and not p.is_visible('#game')
  assert p.evaluate('document.activeElement.id')=='budget-heading'
  press('#resume')
  assert p.is_visible('#game') and not p.is_visible('#app')
  assert p.input_value('#tip')=='13.32'
  assert p.evaluate("document.activeElement.matches('#card h2')")
  p.fill('#tip','')

  press('.go')
  assert p.is_visible('#tip')
  p.select_option('#year','0')
  p.select_option('#year','1')
  for y in (1,0):
   for n,k in enumerate([1,2,7,4,3]):
    assert not p.is_visible('#app') and not p.inner_text('#live')
    if n==0:
     p.focus('#slide')
     p.keyboard.press('ArrowRight')
     assert p.input_value('#tip')=='0.1'
    p.fill('#tip','10')
    press('.go')
    val=p.inner_text('.pop')
    data=json.loads(p.locator('#data').text_content())[0][str(k)][1]
    expect=sum(x[1+y] for x in data.values())*100/[44969599800,45913672800][y]
    assert val==f'{expect:.2f} €'.replace('.',',')
    assert ('höher' if expect>10 else 'niedriger') in p.inner_text('#live')
    assert p.locator('#card > a').get_attribute('href').startswith('https://daten.berlin.de/')
    press('#card summary')
    assert 'Kapitel' in p.inner_text('#card .proof')
    assert p.evaluate('document.documentElement.scrollWidth')<=w
    press('.go')
   assert p.locator('#card tbody tr').count()==5
   assert ('17,22' if y else '17,28') in p.inner_text('.highlight')
   press('#all')
   press('#grid summary')
   assert p.locator('#matrix tr').count()==9
   for i in range(9):
    press('#matrix a[href="#g'+str(i)+'"]')
    assert p.evaluate('document.activeElement.parentElement.id')=='g'+str(i)
    assert '2026 ·' in p.inner_text(f'#g{i} .proof') and '2027 ·' in p.inner_text(f'#g{i} .proof')
    if source:
     evidence=p.inner_text(f'#g{i} .proof')
     pairs=re.findall(r'(202[67]) · ([0-9.]+) € · ID ([0-9]+)',evidence)
     assert len(pairs)==2,pairs
     for yr,amount,ident in pairs:
      row=source[ident]
      assert row['Jahr']==yr and row['Hauptfunktion']==str(i)
      assert amount.replace('.','')==row['Betrag']
      for key in ('Einzelplan','Kapitel','Titel','Bereich'):
       assert key+' '+row[key] in evidence
    press(f'#g{i} summary')
    press(f'#g{i} summary')
    assert 'ID' in p.inner_text(f'#g{i} .proof')
   assert p.evaluate('document.documentElement.scrollWidth')<=w
   press('#resume')
   assert p.is_visible('#all') and not p.is_visible('#app')
   assert p.locator('#card tbody tr').count()==5
   press('#other' if y else '#again')
   assert p.is_visible('#tip') and not p.is_visible('#app')
  assert not errors,errors
 with tempfile.TemporaryDirectory() as d:
  path=Path(d)/'bad.html'
  path.write_text(file.read_text().replace('44969599800','1'))
  p.goto(path.as_uri())
  assert p.is_visible('#error') and not p.is_visible('#game')
 print('OK')
