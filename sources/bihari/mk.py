s=open('/root/w/bho/bho.py',encoding='utf-8').read()
def cut(a,b,new):
  global s
  i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
def r(a,b,n=1):
  global s
  assert s.count(a)>=1,a
  s=s.replace(a,b) if n==0 else s.replace(a,b,n)
cut('"""','D={}','''"""Hindi IRV -> Maithili or Magahi, for the books they lack. python3 gen.py mai|mag [refs]
Same engine as the Bhojpuri draft (sources/bho): it follows the person of the verb through the sentence, word by word, so nothing is left out."""
import json,re,sys,unicodedata,collections
LG=sys.argv[1];M=LG=='mai'
H='/root/w/bihar/';B='/root/w/bho/'
N=lambda s:unicodedata.normalize('NFC',s)
F=json.load(open(B+'freq.json'));F={N(k):v for k,v in F.items()}
''')
cut('D={}','# --- verb tables','''D={}
for l in N(open(H+'words.txt').read()).strip().split('\\n')+N(open(H+'words2.txt').read()).strip().split('\\n'):
  q=l.split(' ')
  if len(q)==3 and q[1 if M else 2]!='=':D[q[0]]='' if q[1]=='-' else q[1 if M else 2].replace('_',' ')
MA='ािीुूेैोौ'
A='ऽ'
''')
KEYS="root cj part p3 p3t p3p p1 p2 pt h3 h3p h1 h2 hb ing obl o2 inf need want f3 f3p f1 f2 s3 s3p s1 s2 im cd"
cut('def reg(b):',"IR['ला']=",'''KK="'''+KEYS+'''".split()
HAB=(' अछि',' छथि',' छी',' छी') if M else (' हे',' हथन',' ही',' हऽ')
def fin(d):
  for k,h in zip(('h3','h3p','h1','h2'),HAB):d[k]=d['hb']+h
  if M:d.setdefault('inf',d['f1']);d['need']=d['obl']+'क';d['want']=d['o2']
  else:d['o2']=d['obl'];d.setdefault('inf',d['obl']);d['need']=d['want']=d['obl']+' के' if 0 else d['obl']+' के';d['want']=d['obl']+' ला'
  return d
def reg(b,tr=True):
  if M:return fin(dict(root=b+'ि',cj=b+"िक'",part=b+'ल',p3=b+('लक' if tr else 'ल'),p3p=b+('लनि' if tr else 'लथि'),p1=b+'लहुं',p2=b+'लहुं',pt=b+'ने',hb=b+'ैत',ing=b+'ैत',obl=b+'बा',o2=b+'ए',f3=b+'त',f3p=b+'ताह',f1=b+'ब',f2=b+'ब',s3=b+'ए',s3p=b+'थि',s1=b+'ी',s2=b+'ू',im=b+'ब',cd=b+'ितए'))
  return fin(dict(root=b,cj=b+'के',part=b+'ल',p3=b+('लक' if tr else 'ल'),p3p=b+'लन',p1=b+'ली',p2=b+'लऽ',pt=b+'ले',hb=b+'ऽ',ing=b+'ते',obl=b+'े',f3=b+'त',f3p=b+'तन',f1=b+'म',f2=b+'वऽ',s3=b+'े',s3p=b+'े',s1=b+'ूँ',s2=b+'ऽ',im=b+'िहऽ',cd=b+'त'))
def caus(b,tr=True):
  s=b[:-1]
  if M:return fin(dict(root=b,cj=b+"क'",part=b+'ओल',p3=s+'ौलक',p3p=s+'ौलनि',p1=s+'ौलहुं',p2=s+'ौलहुं',pt=s+'ौने',hb=s+'बैत',ing=s+'बैत',obl=s+'एबा',o2=b+'बए',f3=b+'ओत',f3p=s+'ौताह',f1=b+'एब',f2=b+'एब',s3=b+'बए',s3p=b+'बथि',s1=b+'बी',s2=b+'उ',im=b+'एब',cd=s+'बितए'))
  return fin(dict(root=b,cj=b+'के',part=b+'वल',p3=s+'ईलक',p3p=s+'ईलन',p1=s+'ईली',p2=s+'ईलऽ',pt=s+'ईले',hb=b+'वऽ',ing=b+'वते',obl=b+'वे',f3=b+'येत',f3p=s+'ईतन',f1=b+'येम',f2=s+'ईवऽ',s3=b+'वे',s3p=b+'वे',s1=b+'ऊँ',s2=b+'वऽ',im=s+'ईहऽ',cd=s+'ईत'))
def intr(b):
  s=b[:-1]
  if M:return fin(dict(root=b,cj=b+"क'",part=b+'एल',p3=b+'एल',p3p=s+'एलथि',p1=s+'एलहुं',p2=s+'एलहुं',pt=b+'एल',hb=b+'इत',ing=b+'इत',obl=s+'एबा',o2=b+'ए',f3=b+'एत',f3p=s+'एताह',f1=b+'एब',f2=b+'एब',s3=b+'ए',s3p=b+'थि',s1=b+'इ',s2=b+'उ',im=b+'एब',cd=s+'इतए'))
  return fin(dict(root=b,cj=b+'के',part=b+'यल',p3=b+'यल',p3p=s+'ईलन',p1=s+'ईली',p2=s+'ईलऽ',pt=b+'यल',hb=b+' ' if 0 else b+'',ing=b+'इत',obl=b+'य',f3=b+'येत',f3p=s+'ईतन',f1=b+'येम',f2=s+'ईवऽ',s3=b+'य',s3p=b+'य',s1=b+'ऊँ',s2=b,im=s+'ईहऽ',cd=s+'ईत'))
KM='root cj part p3 p3p p1 p2 pt hb ing obl o2 f3 f3p f1 f2 s3 s3p s1 s2 im cd'.split()
TM={
'हो':"भ' भ'क' भेल भेल भेलथि भेलहुं भेलहुं भेल होइत होइत होएबा होबए होएत होएताह होएब होएब होअए होथि होइ होउ होएब होइतए",
'जा':"जा जाक' गेल गेल गेलथि गेलहुं गेलहुं गेल जाइत जाइत जएबा जाए जाएत जएताह जाएब जाएब जाए जाथि जाइ जाउ जाएब जइतए",
'आ':"आबि आबिक' आएल आएल अएलथि अएलहुं अएलहुं आएल अबैत अबैत अएबा आबए आओत अओताह आएब आएब आबए आबथि आबी आउ आएब अबितए",
'दे':"द' द'क' देल देलक देलनि देलहुं देलहुं देने दैत दैत देबा देबए देत देताह देब देब दिअए देथि दी दिअ देब दितए",
'ले':"ल' ल'क' लेल लेलक लेलनि लेलहुं लेलहुं लेने लैत लैत लेबा लेबए लेत लेताह लेब लेब लिअए लेथि ली लिअ लेब लितए",
'खा':"खा खाक' खाएल खएलक खएलनि खएलहुं खएलहुं खएने खाइत खाइत खएबा खाए खाएत खएताह खाएब खाएब खाए खाथि खाइ खाउ खाएब खइतए",
'पी':"पीबि पीबिक' पीअल पीलक पीलनि पीलहुं पीलहुं पीने पिबैत पिबैत पीबा पीबए पीत पीताह पीब पीब पीबए पीबथि पीबी पीबू पीब पिबितए",
'कर':"क' क'क' कएल कएलक कएलनि कएलहुं कएलहुं कएने करैत करैत करबा करए करत करताह करब करब करए करथि करी करु करब करितए",
'मर':"मरि मरिक' मरल मरल मरि_गेलथि मरि_गेलहुं मरि_गेलहुं मरल मरैत मरैत मरबा मरए मरत मरताह मरब मरब मरए मरथि मरी मरु मरब मरितए"} if M else {
'हो':'हो होके होल होल होलन होली होलऽ होल होवऽ होते होवे होवे होत होतन होयेम होबऽ होवे होवे होऊँ होवऽ होईहऽ होईत',
'जा':'जा जाके गेल गेल गेलन गेली गेलऽ गेल जा जाते जाय जाय जायेत जईतन जायेम जईबऽ जाय जाय जाऊँ जा जईहऽ जाईत',
'आ':'आ आके आयेल आयेल अईलन अईली अईलऽ आयेल आवऽ आवते आवे आवे आयेत अईतन आयेम अईवऽ आवे आवे आऊँ आवऽ अईहऽ अईत',
'दे':'दे देके देल देलक देलन देली देलऽ देले दे देते देवे देवे देत देतन देम देबऽ देवे देवे देऊँ दऽ दिहऽ देत',
'ले':'ले लेके लेल लेलक लेलन लेली लेलऽ लेले ले लेते लेवे लेवे लेत लेतन लेम लेबऽ लेवे लेवे लेऊँ लऽ लिहऽ लेत',
'खा':'खा खाके खायल खईलक खईलन खईली खईलऽ खईले खा खाते खाय खाय खायेत खईतन खायेम खईबऽ खाय खाय खाऊँ खा खईहऽ खाईत',
'पी':'पी पीके पीयल पीलक पीलन पीली पीलऽ पीले पीयऽ पीते पीये पीये पीयत पीतन पीयम पीबऽ पीये पीये पीऊँ पीयऽ पीहऽ पीत',
'कर':'कर करके करल कईलक कईलन कईली कईलऽ कईले करऽ करते करे करे करत करतन करम करबऽ करे करे करूँ करऽ करिहऽ करत'}
IR={k:fin(dict(zip(KM,v.split()))) for k,v in TM.items()}
for d in IR.values():
  assert len(d)>=25,d
  for k in d:d[k]=d[k].replace('_',' ')
''')
r("IR['ला']={k:('ले '+v) for k,v in IR['आ'].items()}","IR['ला']=reg('आन') if M else {k:('ले '+v) for k,v in IR['आ'].items()}")
cut("R={}\nfor l in","R['सक']['h3']",'''R={}
INTR=set(N('बोल भूल टल आ बैठ उठ निकल चल पहुँच गिर मर लौट मिल रह बच भाग उतर चढ़ बन लग पड़ ठहर बढ़ घट फैल कट सूख काँप थक सो रो फूट टूट जाग दौड़ जल मिट बस हट फिर घूम बीत रुक झुक जी डूब छिप डर बह गूँज चमक जन्म घबरा उग पक खुल छूट चुक सक जुड़ बिगड़ भटक बुझ बिखर घिर फँस फल गल सड़ उपज दिख दीख उजड़ सुलग भड़क लड़ हँस चिल्ला लिपट लटक तड़प कुड़कुड़ा बरस गरज पिघल हो जा').split())
ALT={}
for x in N(open(H+'roots.txt').read()).split('\\n'):
  q=x.split(' ')
  if len(q)==3:ALT[q[0]]=q[1 if M else 2]
def mkroot(a,b,tr):
  if b.startswith('='):return IR.get(b[1:]) or R[b[1:]]
  if b.endswith(':I') or b[-1]=='ा' and not tr:return intr(b.replace(':I',''))
  return caus(b) if b[-1]=='ा' and len(b)>1 else reg(b,tr)
for l in N(open(B+'roots.txt').read()).split('\\n'):
  for x in l.split('|'):
    if ' ' not in x:continue
    a,b=x.split(' ')
    if b[0]=='!' or b.endswith(':LA'):R[a]=IR[a];continue
    b=ALT.get(a,a)
    R[a]=mkroot(a,b,a not in INTR)
''')
r("R['सक']['h3']='सकेला'\n","if M:R['मर']=IR['मर']\n")
r("if r[-1]=='ा':R[r]=caus(r)\n    elif r[-1] not in MA and r[-1]!='्':R[r]=reg(r)","if r[-1]=='ा':R[r]=mkroot(r,ALT.get(r,r),r not in INTR)\n    elif r[-1] not in MA and r[-1]!='्':R[r]=mkroot(r,ALT.get(r,r),r not in INTR)")
cut("PRE={'1'","HON=set(","""if M:
  PRE={'1':'छी','2':'छी','3':'अछि','3p':'छथि'};PAS={'1':'छलहुं','2':'छलहुं','3':'छल','3p':'छलथि'}
else:
  PRE={'1':'ही','2':'हऽ','3':'हे','3p':'हथन'};PAS={'1':'हली','2':'हलऽ','3':'हल','3p':'हलन'}
NEGP={k:('नहि ' if M else 'नऽ ')+v for k,v in PRE.items()}
""")
r("PH=[tuple(x.split('=')) for x in N(open(H+'phrases.txt').read()).strip().split('\\n')]","PH=[(q[0],q[1 if M else 2]) for q in (x.split('=') for x in N(open(H+'phrases.txt').read()).strip().split('\\n'))]")
cut("def noun(w):","PEOPLE=","""def plur(b):
  if M:return b+'सब'
  if b.endswith(('ी','ि')):return b[:-1]+'ियन'
  if b.endswith('ा') and len(b)>3:return b[:-1]+'वन'
  return b+'वन'
def noun(w):
  if w in D:return D[w]
  if '-' in w:return '-'.join(noun(x) if x not in V else x for x in w.split('-'))
  if w in SAME:return w
  for a in('ियों','ओं','ों'):
    if w.endswith(a) and len(w)>len(a)+1:
      s=w[:-len(a)]
      c=[s+'ी',s+'ि'] if a=='ियों' else [s] if a=='ओं' else [s,s+'ा']
      b=max(c,key=lambda k:(F.get(k,0)>0)*(1+F.get(k,0)))
      return plur(D.get(b,b))
  for a,b in(('ियाँ','ी'),('ियां','ी'),('ाएँ','ा'),('ाएं','ा'),('ुएँ','ु'),('ें','')):
    if w.endswith(a) and len(w)>len(a)+1:
      s=w[:-len(a)]+b
      if F.get(s,0)>0 or a!='ें':return plur(D.get(s,s)) if M else D.get(s,s)
  if w.endswith('े') and len(w)>2 and F.get(w[:-1]+'ा',0)>0:
    s=w[:-1]+'ा';return D.get(s,s)
  return w
SAME=set('दोनों तीनों चारों पाँचों सातों बारहों क्यों ज्यों त्यों'.split())
""")
i=s.rindex("INTR=set(N(");j=s.index("def nx_",i);s=s[:i]+s[j:]
r("'\\ue000'<=gap[i].strip()[0]<='\\uf8ff' and hold[ord(gap[i].strip()[0])-0xe000].split(' ')[0] in('के','खातिर','नियन')","'\\ue000'<=gap[i].strip()[0]<='\\uf8ff' and hold[ord(gap[i].strip()[0])-0xe000].split(' ')[0] in('के','+क','+')")
r("nx=='ही':R1[i]=T['ing']+' ही'","nx=='ही':R1[i]=T['ing']+' ही'")
r("R1[i]=T['ing'];R1[i+1]=PAS[p];i+=2;continue","R1[i]=T['hb'];R1[i+1]=PAS[p];i+=2;continue")
r("if a2[0]=='थ':R1[i]=T['ing'];R1[i+1]='';R1[i+2]=PAS[q]\n            else:","if 1:")
r("R1[i+2]=PRE[q]","R1[i+2]=(PAS if a2[0]=='थ' else PRE)[q]")
r(":R1[i]=T['obl']+' के';i+=1;continue",":R1[i]=T['want'] if nt[0]=='चाह' or nx in('चाहता','चाहते','चाहा') else T['need'];i+=1;continue")
r("R1[i]=T['part'];i+=1;continue\n      if ty=='O':R1[i]=T['obl'];i+=1;continue","R1[i]=T['inf'];i+=1;continue\n      if ty=='O':R1[i]=T['obl'] if pp(i) or nx=='का' else T['o2'];i+=1;continue")
r("R1[i]=T['obl']+' '+('वालन' if ty=='Wo' else 'वाली' if ty=='Wf' else 'वाला')","R1[i]=T['o2']+(('बलासब' if ty=='Wo' else 'बाली' if ty=='Wf' else 'बला') if M else ('वालन' if ty=='Wo' else 'वाली' if ty=='Wf' else 'वाला'))")
r("R1[i]='खुद'","R1[i]='स्वयं' if M else 'खुद'")
r("R1[i]='तोहनी'","R1[i]='अहाँसब' if M else 'तोहनी'")
r("R1[i]='ई' if x=='ये' else 'ऊ'","R1[i]='ई' if x=='ये' else 'ओ' if M else 'ऊ'")
r("R1[i]=sing(x)+' लोग'","R1[i]=noun(x)",0)
r("R1[i]='बाकिर'","R1[i]='मुदा' if M else 'बाकि'")
r("R1[i]='बा'","R1[i]=PRE['3']")
r("R1[i]='हो' if nx in V","R1[i]=IR['हो']['root'] if nx in V")
r("else ('होखे' if","else (IR['हो']['s3'] if")
r("if x=='रहे' and nx not in COP and not erg:R1[i]='रहे'","if x=='रहे' and nx not in COP and not erg:R1[i]='रहए' if M else 'रहे'")
r("if x=='दिखाई' and nt[0]=='दे':R1[i]='';ov[i+1]='दिख'","if x=='दिखाई' and nt[0]=='दे':R1[i]='';ov[i+1]='दिख'")
cut("  s=re.sub(' +',' ',s)","def book(c)","""  s=re.sub(' +',' ',s);s=re.sub(' ([,।;?!”’])',r'\\1',s);s=re.sub('([“‘]) ',r'\\1',s)
  s=re.sub(r'(?:^|(?<=[\\s“‘]))\\+',' +',s);s=re.sub(' +',' ',s)
  for a,b in FIX:s=re.sub(a,b,s)
  s=re.sub(r' \\+(?=\\S)','',s);s=s.replace(' + ',' ').replace('+','')
  if M:s=re.sub('ाई(?![\u0901-\u0963])|ाई(?=क|मे|स|के|पर)','ाइ',s.replace('ँ','ं'))
  return re.sub(' +',' ',s).strip()
FIX=[(r'(हमर|अपन) \\+क (लेल|संग|दिस|विषयमे)',r'\\1 \\2'),(r'(हमर) लेल',r'हमरा लेल'),(r'(ओक|एक|जेक|केक)र लेल',r'\\1रा लेल'),(r'(हमर|ओकर|एकर|जेकर|केकर|अपन) लग',r'\\1ा लग'),(r'(अपन|हमर|ओकर) (\\+मे|\\+पर|\\+के)(?![\\u0900-\\u0963])',r'\\1ा \\2'),(r'(अपन|हमर) स\\'',r'\\1ास\\''),(r'\\+क \\+क','+क')] if M else [('के के ','के '),(r'(हमर|तोर|ओकर|एकर|जेकर|केकर|अपन) के (लागी|भीर|साथे|तरफ|जईसन)',r'\\1 \\2'),(r'(हमर|तोर|ओकर|एकर|जेकर|केकर|अपन) (लागी|भीर|साथे|तरफ|जईसन|में|पर|से|के)(?![\\u0900-\\u0963])',r'\\1ा \\2')]
""")
cut("if __name__=='__main__':","\x00" if 0 else "  from multiprocessing","""if __name__=='__main__':
  d=json.load(open('/home/user/bible-translations/existing/hi/IRVHIN.json'))['books']
  if len(sys.argv)>2:
    for a in sys.argv[2:]:
      b,r=a.rsplit(' ',1);c,vs=r.split(':');p,q=(vs.split('-')+[vs])[:2]
      for k in range(int(p),int(q)+1):
        if '-h' in sys.argv:print('  ',d[b][int(c)-1][k-1])
        print(k,conv(d[b][int(c)-1][k-1]))
    sys.exit()
""")
i=s.index("  bs=list(d['v'])");s=s[:i]+"""  T=json.load(open('/home/user/bible-translations/existing/'+('mai/MAIERV' if M else 'mag/MAGERV')+'.json'))['books']
  bs=[b for b in d if b not in T]
  with Pool(4) as pool:o=dict(zip(bs,pool.map(book,[d[b] for b in bs],chunksize=1)))
  json.dump(o,open(H+LG+'.json','w'),ensure_ascii=False)
  print(len(o),sum(len(c) for b in o.values() for c in b))
"""
r("  tk=list(W.finditer(t))","  t=re.sub('(हम|तुम) लोगों?(?![\u0900-\u0963])',r'\\1',t)\n  tk=list(W.finditer(t))")
r("    if x in COP:\n","    if x in POSS and (i==0 or pre[i].strip() or w[i-1] in('और','परन्तु','क्योंकि','तब')):subj='3';erg=False;hon=False;seen=True\n    if x in COP:\n      if i and adj(i-1) and w[i-1] in('का','की','के','मेरा','मेरी','तेरा','तेरी','उसका','उसकी'):hon=False\n")
r("HON=set(","POSS=set(N('मेरा मेरी तेरा तेरी हमारा हमारी तुम्हारा तुम्हारी उसका उसकी उनका उनकी').split())\nHON=set(")
r("'-'.join(noun(x) if x not in V else x for x in w.split('-'))","'-'.join(noun(x) if x not in V else R[V[x][0]]['ing'] if V[x][1]=='Hp' else x for x in w.split('-'))")
r("R1[i]='आ'","R1[i]='आ' if M else 'आउर'")
r("    if x in COP:\n","    if x in('हुए','हुआ','हुई') and i and adj(i-1) and (re.search('(ए|ते|ती|ता)$',w[i-1]) or re.search('[ेाी]$',w[i-1]) and adj(i) and i+1<n and w[i+1] not in V and w[i+1] not in COP and w[i-1] not in('खड़े','खड़ा','खड़ी','इकट्ठे','इकट्ठा','पूरा','पूरी','पूरे','सेना','ऐसा')):R1[i]='';i+=1;continue\n    if x in COP:\n")
r("    if x in POSS","    if re.search('(ियाँ|एँ|[^म]ें)$',x) and x not in WOM and x not in V and x not in COP and not re.search('(में|उन्हें|हमें|तुम्हें|इन्हें|जिन्हें|नहीं)$',x) and not(adj(i) and i+1<n and w[i+1] in V):inan=True;subj='3';hon=False\n    if x in('तू','तुम','मैं','हम','वह','वे','यह','कोई','लोग') or x in HON or re.search('[।?!“”‘’;]',pre[i]) and not re.search('(ियाँ|एँ|ें)$',x):inan=False\n    if x in('तू','तूने'):tu=True\n    elif x in('तुम','तुमने'):tu=False\n    if x in POSS")
r("POSS=set(","WOM=set(N('स्त्रियाँ बेटियाँ वेश्याएँ दासियाँ कन्याएँ रानियाँ कुमारियाँ पत्नियाँ विधवाएँ माताएँ पुत्रियाँ बहनें रखैलियाँ युवतियाँ सहेलियाँ दाइयाँ').split())\nPOSS=set(")
r("i=0\n  def pers","i=0;inan=False;tu=False\n  Z=lambda p:'3' if p=='3p' and inan else p\n  def pers")
for a in("T['h'+p]","PAS[p]","T['p'+p]","T['f'+q]","PRE)[q]","T[p]\n","NEGP[p]"):
  r(a,a.replace('[p]','[Z(p)]').replace('+p]','+Z(p)]').replace('+q]','+Z(q)]').replace('[q]','[Z(q)]'),0)
r("and (r not in INTR or mark or i and w[i-1]=='न'):ty='s3'","and (r not in INTR or mark or i and w[i-1]=='न' or subj=='2' and tu):ty='s3'")
r("elif x in SUB and not pp(i)","elif x in SUB and not(x in('यह','ये','वह') and i and adj(i-1) and w[i-1] in HON) and not(adj(i) and i+1<n and V.get(w[i+1],('',''))[1]=='C') and not pp(i)")
r("if x=='की' and (","if x=='की' and w[max(0,i-1)]!='ही' and (")
r("  if w in SAME:return w\n","  if w in SAME:return w\n  if w.endswith('ाकर') and len(w)>4:return mkroot(w[:-2],w[:-2],True)['cj']\n")
r("TR=set()","for w in list(F)+list(json.load(open(H+'hv.json'))):\n  m=re.match('^(.+?)(ेगा|ेगी|ेंगे|ेंगी|ूँगा|ूँगी|ूंगा|एगा|एगी|एँगे|एँगी|ऊँगा|ऊँगी)$',w)\n  if m and w not in('गूँगा','गूंगा') and m[1] not in R and len(m[1])>1 and F.get(m[1]+'ना',9)>0:\n    q=m[1]\n    if q[-1]=='ा':R[q]=mkroot(q,ALT.get(q,q),q not in INTR)\n    elif q[-1] not in MA and q[-1]!='्':R[q]=mkroot(q,ALT.get(q,q),q not in INTR)\nTR=set()")
r("(i==0 or pre[i].strip() or w[i-1] in('और'","(i==0 or re.search('[,;।:“‘?!]',pre[i]) or w[i-1] in('और'")
r("elif x=='पर' and (pre[i].strip() or i==0)","elif x=='पर' and (re.search('[,;।:“‘?!”’]',pre[i]) or i==0)")
r("if nx=='के' or nx=='करके':","if (nx=='के' or nx=='करके') and r not in NR:")
r("R1[i]=T['cj'];R1[i+1]='';i+=2;continue\n        if end and pre[i].strip()=='' or end and i==0:","R1[i]=T['cj'];R1[i+1]='';i+=2;continue\n        if r in NR and (nx in POST or nx=='करके'):R1[i]=noun(x);i+=1;continue\n        if end and (r not in NR or pre[i].strip()==''):")
r("POSS=set(","NR=set(N('भाग फूल फल हार मार जन चाल बैर मेल बोल लूट पुकार समझ डर जाँच रोक माँग नाप कूद दौड़ चमक पकड़ बाट सोच').split())\nPOSS=set(")
r("and V.get(w[i-1],('',''))[1][:1] in('P','f','s'))" if "and V.get(w[i-1],('',''))[1][:1] in('P','f','s'))" in s else "or V.get(w[i-1],('',''))[1][:1] in('P','f','s'))","or V.get(w[i-1],('',''))[1][:1] in('P','f','s') and x not in('हुए','हुआ','हुई'))")
r("    elif x in('ये','वे') and nx_","    elif M and x=='कोई' and adj(i) and i+1<n and w[i+1] not in V and w[i+1] not in COP and w[i+1] not in POST and w[i+1] not in('नहीं','न','भी','मत','और','उस','उसे','उसको','उनको','उन्हें','मुझे','तुझे','उसके','उसकी','उसका','मेरे','तेरे','अपने','अपनी','अपना','मनुष्य','पुरुष','जो','इस','यह','किसी','व्यक्ति','तुम्हें','हमें','उनके','तो','मेरी','तेरी','ऐसा','एक','तुम','हम','मेरा','ही'):R1[i]='कोनो'\n    elif x in('ये','वे') and nx_")
r("if x=='की' and w[max(0,i-1)]!='ही' and (re","if x=='की' and w[max(0,i-1)]!='ही' and (erg or not(adj(i) and i+1<n and w[i+1] in COP)) and (re")
r("    else:V_=None","    elif x in('लिए','लिये') and adj(i) and i+1<n and w[i+1] in LG_:V_=('ले','Pp')\n    else:V_=None")
r("nt=V.get(nx,(None,''))","nt=V.get(nx,(None,''))\n      if nx in('लिए','लिये') and i+2<n and adj(i+1) and w[i+2] in LG_:nt=('ले','Pp')")
r("POSS=set(","LG_=set(N('गए जाने गया गये जाते जाएँ जाएँगे जाएगा थे हैं हूँ').split())\nPOSS=set(")
r("and not pp(i) and not(erg and not seen):subj='3'","and not pp(i) and not(x in HON and adj(i) and i+1<n and w[i+1] not in V and w[i+1] not in D and pp(i+1)) and not(x in HON and adj(i) and i+1<n and w[i+1] in HON and pp(i+1)) and not(erg and not seen):subj='3'")
r("      if ty=='Pp' and nt[0]=='रख'","      if ty=='Pp' and nt[0]=='रह' and r not in INTR:R1[i]=T['pt'];i+=1;continue\n      if ty=='Pp' and nt[0]=='रख'")
r("    elif x=='तुम' and pp(i)","    elif x=='वह' and i and w[i-1] in('उसने','मैंने','तूने'):R1[i]='ओएह' if M else 'ओही'\n    elif x=='तुम' and pp(i)")
r("FIX=[","FIX=[('(दू|एक)टा (हजार|सय|लाख|करोड़)',r'\\1 \\2'),('(दू|ए)गो (हजार|सौ|लाख|करोड़)',lambda m:('दू ' if m[1]=='दू' else 'एक ')+m[2])]+[")
r("    if x in('तू','तुम','मैं','हम','वह'","    if re.search('(ई|ी)$',x) and x in V and V[x][1][:1]=='P' and i+1<n and w[i+1] in('है','थी') and not erg:inan=True\n    if x in('तू','तुम','मैं','हम','वह'")
open('gen.py','w',encoding='utf-8').write(s)
