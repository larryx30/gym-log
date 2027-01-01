import json,sys
d=json.load(open('tools/training.json'))
p=json.load(open('tools/plan.json'))
h=open('tools/template.html').read().replace('/*DATA*/[]',json.dumps(d,ensure_ascii=False)).replace('/*PLAN*/[]',json.dumps(p,ensure_ascii=False)).replace('/*UPDATED*/',sys.argv[1])
open('index.html','w').write(h)
import re
t=open('tools/template.html').read()
body=''.join(re.findall(r'<figure><svg viewBox="20 8 160 424".*?</figure>',t,re.S))
a=open('tools/app_template.html').read().replace('/*DATA*/[]',json.dumps(d,ensure_ascii=False)).replace('/*UPDATED*/',sys.argv[1]).replace('/*BODY*/',body)
open('app.html','w').write(a)
