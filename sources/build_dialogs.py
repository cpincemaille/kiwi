import os
HERE=os.path.dirname(os.path.abspath(__file__))
import json,glob
out=[]
for f in sorted(glob.glob(os.path.join(HERE,'dialogs*.txt'))):
    cur=None
    for l in open(f,encoding='utf-8').read().splitlines():
        if not l.strip():continue
        if l.startswith('## '):
            t,lv,g=l[3:].split('|');cur={'t':t.strip(),'l':int(lv),'g':g.strip(),'turns':[]};out.append(cur)
        else:
            p=l.split('|');assert len(p)==3,l;cur['turns'].append([x.strip() for x in p])
for d in out:
    for x in d['turns']:
        for s in x: assert '—' not in s and '–' not in s,s
print(len(out),'dialogues',sum(len(d['turns']) for d in out),'turns')
json.dump(out,open(os.path.join(HERE,'..','dialogs.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
