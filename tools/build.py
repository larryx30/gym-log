import json,sys
d=json.load(open('tools/training.json'))
p=json.load(open('tools/plan.json'))
h=open('tools/template.html').read().replace('/*DATA*/[]',json.dumps(d,ensure_ascii=False)).replace('/*PLAN*/[]',json.dumps(p,ensure_ascii=False)).replace('/*UPDATED*/',sys.argv[1])
open('index.html','w').write(h)
