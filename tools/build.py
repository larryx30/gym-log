import json,sys
d=json.load(open('tools/training.json'))
h=open('tools/template.html').read().replace('/*DATA*/[]',json.dumps(d,ensure_ascii=False)).replace('/*UPDATED*/',sys.argv[1])
open('index.html','w').write(h)
