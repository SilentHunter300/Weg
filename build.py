import json,re,sys
sys.path.insert(0,'src')
from content_de_a1 import DE_A1
from content_en import EN
from content_p2 import GRAMMAR_DE, WORK_DE
WORK_DE['lvl']='job'
key=open('src/anon_key.txt').read().strip()
h=open('src/app.html',encoding='utf8').read().replace('__DATA__',json.dumps({"de":DE_A1+[WORK_DE],"en":EN,"grammar":GRAMMAR_DE},ensure_ascii=False)).replace('__KEY__',key)
open('index.html','w',encoding='utf8').write(h)
print(len(h), sum(len(d['w']) for d in DE_A1), sum(len(d['w']) for d in EN))
