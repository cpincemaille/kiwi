import os
HERE=os.path.dirname(os.path.abspath(__file__))
import re,json,glob,sys
src=sorted([f for f in glob.glob(os.path.join(HERE,'*.txt')) if 'dialogs' not in f])
cards=[];seen_en={};seen_fr={};dups=[];errs=[]
US=re.compile(r"\b\w+(iz(e|es|ed|ing|ation|ations)|yz(e|ed|es|ing))\b|\b(color|center|favor|behavior|labor|canceled|canceling|honor|catalog|program me)\b",re.I)
ALLOW={'size','sized','seize','prize','citizen','citizens','capsize'}
for f in src:
    lines=open(f,encoding='utf-8').read().splitlines()
    theme=lines[0].lstrip('# ').strip()
    for n,l in enumerate(lines[1:],2):
        if not l.strip():continue
        p=l.split('|')
        if len(p) not in (3,4) or p[0] not in '123': errs.append((f,n,l));continue
        lv,fr,en=int(p[0]),p[1].strip(),p[2].strip();note=p[3].strip() if len(p)==4 else ''
        for t in (fr,en,note):
            if '—' in t or '–' in t: errs.append((f,n,'DASH '+t))
        for m in US.finditer(en):
            if m.group(0).lower() not in ALLOW: errs.append((f,n,'US? '+m.group(0)+' :: '+en))
        k=re.sub(r'[^a-z0-9]','',en.lower())
        if k in seen_en: dups.append((theme,en,seen_en[k]));continue
        seen_en[k]=theme
        kf=re.sub(r'[^a-zà-ÿ0-9]','',fr.lower())
        if kf in seen_fr:
            seen_fr[kf].setdefault('a',[]).append(en);continue
        card={'c':theme,'l':lv,'f':fr,'e':en,'n':note};seen_fr[kf]=card
        cards.append(card)
print('cards',len(cards),'dups',len(dups),'errs',len(errs))
for e in errs: print('ERR',e)
if '-v' in sys.argv:
    for d in dups: print('DUP',d)
from collections import Counter
print(Counter(c['l'] for c in cards))
json.dump(cards,open(os.path.join(HERE,'..','deck.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
