import json,re,sys,collections,os
os.chdir("/root/w/pnb")
sys.path.insert(0,'/root/w/pnb')
from tr import pa,W
import build as B
T=json.load(open('/root/w/pnb/map.json'))
D={}
def d(s):
  for l in s.strip().split('\n'):
    for x in l.split('|'):
      x=x.strip()
      if x:
        a,b=x.split(' ',1);D[a]=b.strip()
d(open('/root/w/skr/words.txt').read())
# stems: gurmukhi prefix, pnb prefix, skr prefix
S=[]
for l in open('/root/w/skr/stems.txt'):
  for x in l.strip().split('|'):
    p=x.split()
    if len(p)==3:S.append(p)
S.sort(key=lambda x:-len(x[0]))
IRR={'جا':'وی','ہو':'ہو','آ':'آ','دے':'ݙی','دی':'ݙی','لے':'گھن','لی':'گھن','رہ':'رہ','کر':'کری','پے':'پو','پو':'پو','بہ':'ٻہ','کہ':'آکھ','مر':'مر','ڈر':'ݙر'}
def nn(w,p):
  g=re.sub('ੰ(?=[ਨਣਮ])','',w);g=re.sub('ਂ$','',g);g=re.sub('ਂ(?=(ਗ[ਾੇੀ])|$)','',g)
  src=[c for c in g if c in 'ਨਣੰਂ'];tg=[i for i,c in enumerate(p) if c=='ن']
  if len(src)==len(tg):
    p=list(p)
    for c,i in zip(src,tg):
      if c=='ਣ':p[i]='ݨ'
    return ''.join(p)
  if 'ਣ' in w and 'ਨ' not in w and len(tg)==1 and 'ੰ' not in w:return p.replace('ن','ݨ')
  return p
FUT=[('ਾਂਗ[ਾੀ]$','ساں'),('ਾਂਗੇ$','سوں'),('ਾਂਗੀਆਂ$','سوں'),('[ੇਏ]ਂਗ[ਾੀ]$','سیں'),('[ੇਏ]ਗ[ਾੀ]$','سی'),('[ਣਨ]ਗੇ$','سن'),('[ਣਨ]ਗੀਆਂ$','سن'),('[ੋਓ]ਗੇ$','سو'),('[ੋਓ]ਗੀਆਂ$','سو')]
INTR=set(open('/root/w/skr/intr.txt').read().split())
def fut(w):
  for r,e in FUT:
    m=re.search(r,w)
    if m:
      st=w[:m.start()]
      st=re.sub('ਵ$','',st) if len(st)>1 else st
      return st,e
def word(w):
  if w in D:return D[w]
  p=T.get(w,w)
  f=fut(w)
  if f and re.search(' ?گ(ا|ی|ے|یاں)$',p):
    st,e=f
    base=re.sub(' ?گ(ا|ی|ے|یاں)$','',p)
    base=re.sub('(اواں|اوے|اون|وو|وے|واں|اں|ؤ|یں|ے|ن|و)$',lambda m:'ا' if m[0] in('اواں','اوے','اون') else '',base)
    b=stem(st,base);b=nn(st,b)
    if st in INTR or b[-1] in 'اویہ':return b+e
    return b+'ی'+e
  p=stem(w,p)
  return nn(w,p)
def stem(w,p):
  for g,a,b in S:
    if w.startswith(g) and p.startswith(a):return b+p[len(a):]
  # geminate implosives in native words
  for g,a,b in(('ੱਗ','گ','ڳ'),('ੱਜ','ج','ڄ'),('ੱਡ','ڈ','ݙ'),('ੱਬ','ب','ٻ')):
    if g in w and 'ਰੱਬ' not in w and p.count(a)==1 and not w.startswith({'ڳ':'ਗ','ڄ':'ਜ','ݙ':'ਡ','ٻ':'ਬ'}[b]):p=p.replace(a,b)
  if w[0]=='ਡ' and p[0]=='ڈ' and w[1:3]!='ੇਰ':p='ݙ'+p[1:]
  return p
G=B.G
NB=f'(?<![{G}])';NA=f'(?![{G}])'
def r(a,b):return re.compile(NB+a+NA),b
CTX=[(re.compile(NB+'ਦੇ(?= (ਦਿੱਤ|ਦਿੰਦ|ਦਿਓ|ਦੇਵ|ਦੇਣ|ਦਿਆਂ|ਕੇ|ਸਕ|ਰਿਹਾ|ਰਹੇ|ਰਹੀ))'),'ݙے'),r('ਦੇ(?=[।,;?!”’])','ݙے'),
 r('(ਕਰ|ਬਣਾ|ਤੋੜ|ਛੱਡ|ਪਾ|ਬਚਾ|ਮਾਰ|ਕੱਢ|ਵਧਾ) ਦੇ',lambda m:word(m[1])+' ݙے'),
 (re.compile(NB+'ਜਾਣ(?= (ਲੈ|ਲਓ|ਲਵ|ਸਕ|ਲਿਆ|ਕੇ))'),'ڄاݨ'),(re.compile(NB+'ਲਿਆ ਕੇ'+NA),'گھن آ کے'),(re.compile(f'([{G}]+(?:ਿਆ|ਇਆ|ੀ|ਈ|ੇ|ਏ|ੀਆਂ|ਈਆਂ|ਦਾ|ਤਾ)) (ਹੋਇਆ|ਹੋਈ|ਹੋਏ|ਹੋਈਆਂ)'+NA),lambda m:m[0] if m[1] in('ਵੀ','ਹੀ','ਦੇ','ਦੀ','ਦਾ','ਨਹੀ') else word(m[1])+' '+{'ਹੋਇਆ':'ہویا','ਹੋਈ':'ہوئی','ਹੋਏ':'ہوئے','ਹੋਈਆਂ':'ہوئیاں'}[m[2]]),
 r('ਕਰਨ(?= ?([।,;?!”’]|ਅਤੇ|ਤਾਂ|ਜੋ))','کرن'),r('ਜਾਣ(?= ?([।,;?!”’]|ਅਤੇ|ਤਾਂ|ਜੋ))','ونجن'),r('ਹੋਣ(?= ?([।,;?!”’]|ਅਤੇ|ਤਾਂ|ਜੋ))','ہوون'),r('ਆਉਣ(?= ?([।,;?!”’]|ਅਤੇ|ਤਾਂ|ਜੋ))','آون'),
 r('ਨਹੀਂ ਸੀ','نہ ہا'),r('ਨਹੀਂ ਸਨ','نہ ہَن'),
 r('ਹੋ (ਗਿਆ|ਗਈ|ਗਏ|ਗਈਆਂ|ਜਾਵੇ|ਜਾਓ|ਜਾਵੇਗਾ|ਜਾਵੇਗੀ|ਜਾਣਗੇ|ਜਾਣਗੀਆਂ|ਜਾਂਦਾ|ਜਾਂਦੀ|ਜਾਂਦੇ|ਜਾਣ|ਜਾਵਾਂ|ਜਾਵਾਂਗਾ|ਕੇ)',lambda m:'تھی '+word(m[1])),
 r(f'([{G}]+(?:ੀ|ਈ)) ਸੀ',lambda m:word(m[1])+(' ہا' if m[1] in('ਹੀ','ਵੀ','ਕੋਈ','ਆਦਮੀ','ਭਾਈ') else ' ہئی'))]
import re as _r
FX=[(' او کوں ',' اوں کوں '),(' او دا ',' اوں دا '),(' او دے ',' اوں دے '),(' او دی ',' اوں دی '),(' او دیاں ',' اوں دیاں '),(' او نے ',' اوں نے '),('ایہ کوں','ایں کوں'),('رہن وال','رہݨ وال'),('کرن وال','کرݨ وال'),('دین وال','ݙیوݨ وال'),(' ایتھے ',' اِتھاں '),('آپݨے-آپݨے','آپݨے آپݨے'),('جہان کوں ایہناں پیار','جہان کوں اتنا پیار'),('دا پاروں','دا سبب'),('سکھ دین والے','سکھ ݙیوݨ والے'),(' اوہنے ',' اوں نے '),('ݨبوت','نبوت'),('مݨت','منت'),('کماݨ','کمان'),('گھراݨ','گھران'),('جݙاں وی','جݙاں وی'),('سچ-مچ','سچ مچ'),('جانیساں','ویساں'),('شانت','تسلی'),('اسمان راج','اسمان دا راج'),('حتیاں، ','حتیاں، ')]
def conv(t,b):
  t=_r.sub('ਦੋਸ਼[- ]?ਰਹਿਤ','ਬੇਐਬ',t);t=t.replace('॥','।').replace('ਬੇਐਬ','بے عیب').replace('\u200d','').replace('\u200c','')
  for x,v in B.P:t=x.sub(v,t)
  if b not in('Leviticus','Deuteronomy','Proverbs','Psalms','Matthew','Mark','Luke','Isaiah'):t=_r.sub(f'(?<![{G}])ਸੂਰ(?![{G}])','صور',t)
  elif b in('Matthew','Mark','Luke','Psalms','Isaiah'):t=_r.sub(f'(?<![{G}])ਸੂਰ(?= (ਅਤੇ|ਤੇ|ਦੇ|ਦੀ|ਦਾ|ਨੂੰ|ਵਿ))','صور',t)
  for x,v in CTX:t=x.sub(v,t)
  t=_r.sub(f'(?<![{G}])(ਦਾ|ਦੇ) ਕਾਰਨ(?= (ਇਹ|ਹੈ))',r'\1 سبب',t)
  t=_r.sub(f'([{G}]+(?:ਾਉ|ਖ|ਲ|ਰੱਖ|ੜ|ਟ|ਜ|ਗ))ਣ(?= ?([।,;?!”’]|ਅਤੇ|ਤਾਂ))',lambda m:word(m[1]+'ਣ')[:-1]+'ن' if word(m[1]+'ਣ').endswith('ݨ') and m[1] not in('ਮਿਲ','ਰਲ','ਆਖ') else m[0],t)
  t=W.sub(lambda m:word(m[0]),t)
  t=B.conv(t,b)
  for a,c in FX:t=t.replace(a,c)
  t=t.replace('اناج پانی','اناج پاݨی')
  return t
if __name__=='__main__':
  if len(sys.argv)>1:
    a,b=map(int,sys.argv[1:3]);L=list(T)
    print('|'.join(f'{w} {word(w)}' for w in L[a:b] if w not in D and (len(sys.argv)<4 or word(w)!=T[w])));sys.exit()
  out={b:[[conv(v,b) if v else v for v in ch] for ch in pa[b]] for b in pa}
  json.dump({'v':out,'gaps':[],'merged':[]},open('/root/w/out/skr.json','w'),ensure_ascii=False)
  print(collections.Counter(c for b in out for ch in out[b] for v in ch for c in (v or '') if '\u0a00'<=c<='\u0a7f'))
