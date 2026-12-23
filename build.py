import json,re,sys
sys.path.insert(0,'src')
from content_de_a1 import DE_A1
from content_en import EN
from content_p2 import GRAMMAR_DE, WORK_DE
from content_de_a2b1 import DE_A2, DE_B1, GRAMMAR_A2, GRAMMAR_B1
from content_en_more import EN_LOW, EN_C2_MORE
from content_exams import EXAMS
WORK_DE['lvl']='job'
for d in DE_A1: d['lvl']='A1'
for d in DE_A2: d['lvl']='A2'
for d in DE_B1: d['lvl']='B1'
for g in GRAMMAR_DE: g['lvl']='A1'
for d in EN:
    if d['id']=='enC2': d['w']=d['w']+[x for x in EN_C2_MORE]
key=open('src/anon_key.txt').read().strip()
h=open('src/app.html',encoding='utf8').read().replace('__DATA__',json.dumps({"de":DE_A1+DE_A2+DE_B1+[WORK_DE],"en":EN_LOW+EN,"grammar":GRAMMAR_DE+GRAMMAR_A2+GRAMMAR_B1,"exams":EXAMS},ensure_ascii=False)).replace('__KEY__',key)
open('index.html','w',encoding='utf8').write(h)
print(len(h), sum(len(d['w']) for d in DE_A1+DE_A2+DE_B1), sum(len(d['w']) for d in EN_LOW+EN))
