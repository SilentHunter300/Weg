import json,re,sys
sys.path.insert(0,'src')
from content_de_a1 import DE_A1
from content_en import EN
from content_p2 import GRAMMAR_DE, WORK_DE
from content_de_a2b1 import DE_A2, DE_B1, GRAMMAR_A2, GRAMMAR_B1
from content_en_more import EN_LOW, EN_C2_MORE
from content_exams import EXAMS
from content_de_a1x import DE_A1X
from content_de_a1y import DE_A1Y
from content_de_a2x import DE_A2X
from content_de_a2y import DE_A2Y
from content_de_b1x import DE_B1X
from content_de_b1y import DE_B1Y
from content_de_b1z import DE_B1Z
from content_de_b1w import DE_B1W
from content_de_b1v import DE_B1V
from content_de_mix1 import DE_A1Z, DE_A2Z, DE_B1U
from content_de_mix2 import DE_A2W, DE_B1T
from content_b1_drills_verbs import DRILLS_B1, VERBS
from content_drills import DRILLS
from content_gram_a1x import GRAMMAR_A1X, DRILLS_A1X
from content_gram_a2x import GRAMMAR_A2X, DRILLS_A2X
from content_gram_b1x import GRAMMAR_B1X, DRILLS_B1X
from content_exams2 import EXAMS_V
from content_tasks import TASKS
from content_en_grammar import GRAMMAR_EN, DRILLS_EN, PLACEMENT_EN
from content_en_vocab2 import EN_MORE
from content_en_low2 import EN_LOW2
from content_es_a1 import ES_A1
from content_es_a1b import ES_A1B
from content_es_a1g import GRAMMAR_ES_A1, DRILLS_ES_A1
from content_es_a2 import ES_A2
from content_es_a2b import ES_A2B
from content_es_a2g import GRAMMAR_ES_A2, DRILLS_ES_A2
from content_es_exams import ES_EXAMS, ES_TASKS
DRILLS.update(DRILLS_ES_A2)
DRILLS.update(DRILLS_ES_A1)
_hes={w[0].lower() for d in ES_A1 for w in d['w']}
for d in ES_A1B+ES_A2+ES_A2B:
    keep=[]
    for w in d['w']:
        k=w[0].lower()
        if k in _hes: continue
        _hes.add(k); keep.append(w)
    d['w']=keep
from content_en_exams import EN_EXAMS, BIZ_TASKS
EXAMS={k:v for l in ['A1','A2','B1'] for k,v in [(l,EXAMS[l]),(l+' · 2',EXAMS_V[l+' · 2']),(l+' · 3',EXAMS_V[l+' · 3'])]}
EXAMS.update(EN_EXAMS)
EXAMS.update(ES_EXAMS)
_have={w[0].lower() for d in EN_LOW+EN for w in d['w']}
for d in EN_LOW2+EN_MORE:
    keep=[]
    for w in d['w']:
        k=w[0].lower()
        if k in _have: continue
        _have.add(k); keep.append(w)
    d['w']=keep
DRILLS.update(DRILLS_B1)
DRILLS.update(DRILLS_A1X)
DRILLS.update(DRILLS_A2X)
DRILLS.update(DRILLS_B1X)
DRILLS.update(DRILLS_EN)
for g in GRAMMAR_B1X: g['lvl']='B1'
for g in GRAMMAR_A2X: g['lvl']='A2'
VERBS['lvl']='verbs'
import re as _re
for d in DE_A1X+DE_A1Y+DE_A1Z: d['lvl']='A1'
for d in DE_A2X+DE_A2Y+DE_A2Z+DE_A2W: d['lvl']='A2'
for d in DE_B1X+DE_B1Y+DE_B1Z+DE_B1W+DE_B1V+DE_B1U+DE_B1T: d['lvl']='B1'
# الديكات القديمة متتغيرش أبداً (عشان أرقام الكروت). الكلمات الجديدة بس هي اللي بتتشال لو متكررة.
_key=lambda x:_re.sub(r',.*$','',x.lower()).strip()
_seen={_key(w[0]) for d in DE_A1+DE_A2+DE_B1 for w in d['w']}
for d in DE_A1X+DE_A1Y+DE_A1Z+DE_A2X+DE_A2Y+DE_A2Z+DE_A2W+DE_B1U+DE_B1T+DE_B1X+DE_B1Y+DE_B1Z+DE_B1W+DE_B1V:
    d['w']=[w for w in d['w'] if not (_key(w[0]) in _seen or _seen.add(_key(w[0])))]
WORK_DE['lvl']='job'
for d in DE_A1: d['lvl']='A1'
for d in DE_A2: d['lvl']='A2'
for d in DE_B1: d['lvl']='B1'
for g in GRAMMAR_DE+GRAMMAR_A1X: g['lvl']='A1'
for d in EN:
    if d['id']=='enC2': d['w']=d['w']+[x for x in EN_C2_MORE]
key=open('src/anon_key.txt').read().strip()
h=open('src/app.html',encoding='utf8').read().replace('__DATA__',json.dumps({"de":DE_A1+DE_A1X+DE_A1Y+DE_A1Z+DE_A2+DE_A2X+DE_A2Y+DE_A2Z+DE_A2W+DE_B1+DE_B1X+DE_B1Y+DE_B1Z+DE_B1W+DE_B1V+DE_B1U+DE_B1T+[WORK_DE,VERBS],"en":EN_LOW+EN_LOW2+EN+EN_MORE,"es":ES_A1+ES_A1B+ES_A2+ES_A2B,"grammar":GRAMMAR_DE+GRAMMAR_A1X+GRAMMAR_A2+GRAMMAR_A2X+GRAMMAR_B1+GRAMMAR_B1X+GRAMMAR_EN+GRAMMAR_ES_A1+GRAMMAR_ES_A2,"exams":EXAMS,"tasks":TASKS,"place":PLACEMENT_EN,"biz":BIZ_TASKS,"estasks":ES_TASKS,"drills":DRILLS},ensure_ascii=False)).replace('__KEY__',key)
open('index.html','w',encoding='utf8').write(h)
print(len(h), [sum(len(d['w']) for d in L) for L in (DE_A1+DE_A1X+DE_A1Y+DE_A1Z,DE_A2+DE_A2X+DE_A2Y+DE_A2Z+DE_A2W,DE_B1+DE_B1X+DE_B1Y+DE_B1Z+DE_B1W+DE_B1V+DE_B1U+DE_B1T)], sum(len(d['w']) for d in EN_LOW+EN_LOW2+EN+EN_MORE), 'es', [sum(len(d['w']) for d in x) for x in (ES_A1+ES_A1B,ES_A2+ES_A2B)])
