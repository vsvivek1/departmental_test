#!/usr/bin/env python3
"""Group facts_book files into lessons: python3 -I tools/make_lessons.py <paper> <book substring,...> <facts_book file,...>"""
import json,sys,re
paper,books,files=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(',')
facts=[x for f in files for x in json.load(open(f'data/{f}')) if any(b in x['quote']['book'] for b in books)]
lessons=[];cur=None
def unit(t): return re.sub(r'^[^:]*:\s*','',t).strip() or t
for x in facts:
    u=x['topic']
    if cur and (cur['unit']==u and len(cur['facts'])<6 or len(cur['facts'])<3 and len(cur['facts'])+0<6 and False):
        cur['facts'].append(x)
    elif cur and len(cur['facts'])<4 and u!=cur['unit']:
        cur['facts'].append(x); cur['unit']=cur['unit']
    else:
        cur={'unit':u,'facts':[x]};lessons.append(cur)
for i,l in enumerate(lessons,1):
    l['slug']=f'p-{i:02d}';l['title']=f"{l['unit']} ({i})"
json.dump([{k:l[k] for k in('slug','unit','title','facts')} for l in lessons],open(f'data/lessons/{paper}.json','w'),indent=1,ensure_ascii=False)
print(paper,len(facts),'facts',len(lessons),'lessons')
