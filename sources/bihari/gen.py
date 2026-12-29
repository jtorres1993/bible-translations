"""Hindi IRV -> Maithili or Magahi, for the books they lack. python3 gen.py mai|mag [refs]
Same engine as the Bhojpuri draft (sources/bho): it follows the person of the verb through the sentence, word by word, so nothing is left out."""
import json,re,sys,unicodedata,collections
LG=sys.argv[1];M=LG=='mai'
H='/root/w/bihar/';B='/root/w/bho/'
N=lambda s:unicodedata.normalize('NFC',s)
F=json.load(open(B+'freq.json'));F={N(k):v for k,v in F.items()}
D={}
for l in N(open(H+'words.txt').read()).strip().split('\n')+N(open(H+'words2.txt').read()).strip().split('\n'):
  q=l.split(' ')
  if len(q)==3 and q[1 if M else 2]!='=':D[q[0]]='' if q[1]=='-' else q[1 if M else 2].replace('_',' ')
MA='ािीुूेैोौ'
A='ऽ'
# --- verb tables: form name -> Bhojpuri, per person
KK="root cj part p3 p3t p3p p1 p2 pt h3 h3p h1 h2 hb ing obl o2 inf need want f3 f3p f1 f2 s3 s3p s1 s2 im cd".split()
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
IR['ला']=reg('आन') if M else {k:('ले '+v) for k,v in IR['आ'].items()}
R={}
INTR=set(N('बोल भूल टल आ बैठ उठ निकल चल पहुँच गिर मर लौट मिल रह बच भाग उतर चढ़ बन लग पड़ ठहर बढ़ घट फैल कट सूख काँप थक सो रो फूट टूट जाग दौड़ जल मिट बस हट फिर घूम बीत रुक झुक जी डूब छिप डर बह गूँज चमक जन्म घबरा उग पक खुल छूट चुक सक जुड़ बिगड़ भटक बुझ बिखर घिर फँस फल गल सड़ उपज दिख दीख उजड़ सुलग भड़क लड़ हँस चिल्ला लिपट लटक तड़प कुड़कुड़ा बरस गरज पिघल हो जा').split())
ALT={}
for x in N(open(H+'roots.txt').read()).split('\n'):
  q=x.split(' ')
  if len(q)==3:ALT[q[0]]=q[1 if M else 2]
def mkroot(a,b,tr):
  if b.startswith('='):return IR.get(b[1:]) or R[b[1:]]
  if b.endswith(':I') or b[-1]=='ा' and not tr:return intr(b.replace(':I',''))
  return caus(b) if b[-1]=='ा' and len(b)>1 else reg(b,tr)
for l in N(open(B+'roots.txt').read()).split('\n'):
  for x in l.split('|'):
    if ' ' not in x:continue
    a,b=x.split(' ')
    if b[0]=='!' or b.endswith(':LA'):R[a]=IR[a];continue
    b=ALT.get(a,a)
    R[a]=mkroot(a,b,a not in INTR)
if M:R['मर']=IR['मर']
# automatic roots from the Hindi text itself
for w,n in F.items():
  if w.endswith('ना') and len(w)>3:
    r=w[:-2]
    if r in R or not (F.get(r+'ता',0)+F.get(r+'ते',0)+F.get(r+'ती',0)>0 or F.get(r+'ने',0)>1 and F.get(r+'कर',0)>0):continue
    if r[-1]=='ा':R[r]=mkroot(r,ALT.get(r,r),r not in INTR)
    elif r[-1] not in MA and r[-1]!='्':R[r]=mkroot(r,ALT.get(r,r),r not in INTR)
for w in list(F)+list(json.load(open(H+'hv.json'))):
  m=re.match('^(.+?)(ेगा|ेगी|ेंगे|ेंगी|ूँगा|ूँगी|ूंगा|एगा|एगी|एँगे|एँगी|ऊँगा|ऊँगी)$',w)
  if m and w not in('गूँगा','गूंगा') and m[1] not in R and len(m[1])>1 and F.get(m[1]+'ना',9)>0:
    q=m[1]
    if q[-1]=='ा':R[q]=mkroot(q,ALT.get(q,q),q not in INTR)
    elif q[-1] not in MA and q[-1]!='्':R[q]=mkroot(q,ALT.get(q,q),q not in INTR)
TR=set() # filled below: roots that take ने
V={}
def put(w,r,t,extra=0):
  w=N(w)
  if w not in V:V[w]=(r,t)
IRP={'हो':('हुआ','हुए','हुई','हुईं'),'जा':('गया','गए','गई','गईं'),'दे':('दिया','दिए','दी','दीं'),'ले':('लिया','लिए','ली','लीं'),'कर':('किया','किए','की','कीं'),'पी':('पिया','पिए','पी','पीं')}
for r in R:
  c=r[-1] in MA or r=='आ'
  p=IRP.get(r) or ((r+'या',r+'ए',r+'ई',r+'ईं') if c else (r+'ा',r+'े',r+'ी',r+'ीं'))
  if r in('सो','रो','धो','बो','खो','ढो'):p=(r+'या',r+'ए',r+'ई',r+'ईं')
  if r=='जी':p=('जिया','जिए','जी','जीं')
  if r=='सी':p=('सिया','सिए','सी','सीं')
  if r=='छू':p=('छुआ','छुए','छुई','छुईं')
  for w,t in zip(p,('Ps','Pp','Pf','Pq')):
    if (r,w) not in(('कर','की'),('ले','लिए'),('पी','पी'),('जी','जी'),('सी','सी')):put(w,r,t)
  put(p[1].replace('ए','ये'),r,'Pp')
  put(r+'ता',r,'Hs');put(r+'ते',r,'Hp');put(r+'ती',r,'Hf');put(r+'तीं',r,'Hq')
  put(r+'ना',r,'I');put(r+'ने',r,'O');put(r+'नी',r,'I')
  put(r+'कर',r,'C');put(r+'करके',r,'C')
  put(r+'नेवाला',r,'W');put(r+'नेवाले',r,'W');put(r+'नेवाली',r,'Wf');put(r+'नेवालों',r,'Wo')
  if c and r not in('दे','ले','हो'):
    z=dict(f1='ऊँगा',f3='एगा',f3p='एँगे',f2='ओगे',s1='ऊँ',s3='ए',s3p='एँ',s2='ओ')
  elif r in('दे','ले'):
    q=r[0];z=None
    for t,w in dict(f1='ूँगा',f3='ेगा',f3p='ेंगे',f2='ोगे',s1='ूँ',s3p='ें',s2='ो').items():put(q+w,r,t)
    put(q+'ेगी',r,'f3');put(q+'ूँगी',r,'f1');put(q+'ेंगी',r,'f3p')
  elif r=='हो':
    z=None
    for w,t in dict(होऊँगा='f1',हूँगा='f1',होगा='f3',होगी='f3',होंगे='f3p',होंगी='f3p',होगे='f2',होगी_='f3',होऊँ='s1',होए='s3',हों='s3p',होओ='s2',होवे='s3').items():put(w,r,t)
  else:z=dict(f1='ूँगा',f3='ेगा',f3p='ेंगे',f2='ोगे',s1='ूँ',s3='े',s3p='ें',s2='ो')
  if z:
    for t,x in z.items():
      put(r+x,r,t)
      if x.endswith('गा'):put(r+x[:-1]+'ी',r,t)
      if x.endswith('गे'):put(r+x[:-1]+'ी',r,t)
      if 'एँ' in x:put(r+x.replace('एँ','एं'),r,t)
    if r=='पी':
      for w,t in dict(पीऊँगा='f1',पीएगा='f3',पीएँगे='f3p',पीओगे='f2',पिओ='s2',पीए='s3').items():put(w,r,t)
  put(r+('इए' if c else 'िए'),r,'s1');put(r+('इये' if c else 'िये'),r,'s1')
for r in R:put(r,r,'R')
for w in 'झाड़ी घटी सामने घुटने टुकड़े पहले दाने ताने बदले पाले जोड़ी चोटी बाटी घड़ी गाड़ी नापा जोड़े बाँटा माला माले ढाले ताले ताला डाली गड़े जूते साधे सीधे सीधी सीधा आपे पूजा आती_ सजा हरी हरे भरोसा गिनती चढ़ाई लड़ाई कमाई चराई बुवाई दुहाई सुनवाई बड़ाई भलाई छाती बत्ती बस्ती गले मेले ठीक फिर बस की पर जन्म हार फूल फल भर मन समझ बैर मेल सा भला सोना सोने गाए माने जी सी हो दे'.split():
  if w in('हो','दे'):continue
  V.pop(N(w),None)
V[N('किया')]=('कर','Ps')
for a,b in(('दीजि','दे'),('लीजि','ले'),('कीजि','कर')):
  for z in('ए','ये'):V[N(a+z)]=(b,'s1')
for w in list(V):
  if w in D and w not in('बचा','जल','होकर','लेकर'):V.pop(w)
COP={'है':'c3','हैं':'c3p','हूँ':'c1','हो':'c2','था':'w3','थे':'w3p','थी':'w3','थीं':'w3p'}
if M:
  PRE={'1':'छी','2':'छी','3':'अछि','3p':'छथि'};PAS={'1':'छलहुं','2':'छलहुं','3':'छल','3p':'छलथि'}
else:
  PRE={'1':'ही','2':'हऽ','3':'हे','3p':'हथन'};PAS={'1':'हली','2':'हलऽ','3':'हल','3p':'हलन'}
NEGP={k:('नहि ' if M else 'नऽ ')+v for k,v in PRE.items()}
WOM=set(N('स्त्रियाँ बेटियाँ वेश्याएँ दासियाँ कन्याएँ रानियाँ कुमारियाँ पत्नियाँ विधवाएँ माताएँ पुत्रियाँ बहनें रखैलियाँ युवतियाँ सहेलियाँ दाइयाँ').split())
NR=set(N('भाग फूल फल हार मार जन चाल बैर मेल बोल लूट पुकार समझ डर जाँच रोक माँग नाप कूद दौड़ चमक पकड़ बाट सोच').split())
LG_=set(N('गए जाने गया गये जाते जाएँ जाएँगे जाएगा थे हैं हूँ').split())
POSS=set(N('मेरा मेरी तेरा तेरी हमारा हमारी तुम्हारा तुम्हारी उसका उसकी उनका उनकी').split())
HON=set('यीशु परमेश्वर यहोवा प्रभु मूसा दाऊद राजा अब्राहम याकूब इसहाक यूसुफ पतरस पौलुस यूहन्ना हारून शाऊल सुलैमान यहोशू शमूएल एलिय्याह एलीशा यिर्मयाह यशायाह मसीह फ़िरौन पिलातुस हेरोदेस नबी याजक दूत स्वर्गदूत अय्यूब नूह अब्राम योनातान पिता गिदोन शिमशोन दानिय्येल नबूकदनेस्सर हिजकिय्याह मरियम सारा एस्तेर मोर्दकै एसाव लाबान बिलाम योआब अबशालोम आसा अहाब येहू यारोबाम शमौन'.split())
HON={N(x) for x in HON}
SUB=HON|{N(x) for x in 'लोग प्रजा सेना मनुष्य पुरुष स्त्री कोई वह यह वे ये जो कौन दास पुत्र भाई याजकों'.split()}
POST=set('ने को का की के से में पर तक लिये लिए पास साथ समान ओर द्वारा'.split())
PH=[(q[0],q[1 if M else 2]) for q in (x.split('=') for x in N(open(H+'phrases.txt').read()).strip().split('\n'))]
W=re.compile('[\u0900-\u0963\u0971-\u097f]+(?:-[\u0900-\u0963\u0971-\u097f]+)*')
def plur(b):
  if M:return b+'सब'
  if b.endswith(('ी','ि')):return b[:-1]+'ियन'
  if b.endswith('ा') and len(b)>3:return b[:-1]+'वन'
  return b+'वन'
def noun(w):
  if w in D:return D[w]
  if '-' in w:return '-'.join(noun(x) if x not in V else R[V[x][0]]['ing'] if V[x][1]=='Hp' else x for x in w.split('-'))
  if w in SAME:return w
  if w.endswith('ाकर') and len(w)>4:return mkroot(w[:-2],w[:-2],True)['cj']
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
PEOPLE={N(x) for x in 'राजा नेता दाता वक्ता माता पिता श्रोता कर्ता भविष्यद्वक्ता देवता'.split()}
def nx_(w,gap,i):
  if i+1>=len(w) or gap[i].strip():return False
  y=w[i+1];return y in('सब','दोनों','दो','तीन','तीनों','ही') or (y not in V and re.search('(ें|याँ|एँ|यां)$',y) is not None)
def sing(x):
  if x=='लोगों':return 'लोग'
  s=x[:-2]
  if x.endswith('ियों'):s=x[:-4]+'ी'
  elif x.endswith('इयों'):s=x[:-4]+'ई'
  elif x.endswith('ों') and not x.endswith('ओं'):s=x[:-2]+'ा' if F.get(x[:-2]+'ा',0)>F.get(x[:-2],0) else x[:-2]
  y=D.get(s,s);return re.sub(' लोग$','',y)
NAME=re.compile('(य्याह|एल|आह)$')
def snd(w):
  return w
def conv(t):
  t=N(t)
  t=t.replace('अतः','इसलिए')
  hold=[]
  for a,b in PH:
    if a in t:
      t=re.sub('(?<![\u0900-\u0963])'+a+'(?![\u0900-\u0963])',lambda m:(hold.append(b),chr(0xe000+len(hold)-1))[1],t)
  t=re.sub('(हम|तुम) लोगों?(?![ऀ-ॣ])',r'\1',t)
  tk=list(W.finditer(t));w=[m[0] for m in tk];n=len(w)
  gap=[t[tk[i].end():tk[i+1].start()] if i+1<n else '।' for i in range(n)]
  pre=[(gap[i-1] if i else '।') for i in range(n)]
  R1=[None]*n;subj='3';hon=False;erg=False;drop=set()
  adj=lambda i:gap[i].strip()==''
  pp=lambda i:(adj(i) and i+1<n and (w[i+1] in POST or w[i+1]=='सब' and i+2<n and w[i+2] in POST)) or (gap[i].strip()!='' and '\ue000'<=gap[i].strip()[0]<='\uf8ff' and hold[ord(gap[i].strip()[0])-0xe000].split(' ')[0] in('के','+क','+'))
  ov={};seen=True;mark=False;stack=None
  i=0;inan=False;tu=False
  Z=lambda p:'3' if p=='3p' and inan else p
  def pers(form): # person for ambiguous Hindi forms
    return subj
  while i<n:
    x=w[i]
    if re.search('[।?!“”‘’;:]',pre[i]):
      if re.search('[।?!“”‘’]',pre[i]):subj='3';hon=False;erg=False
    if re.search('[।?!“”‘’]',pre[i]):seen=True;mark=False
    if x=='जो' and i and w[i-1] not in('मैं','तू','तुम','हम','हे') and subj!='3' and stack is None:stack=(subj,erg,hon,seen);subj='3';erg=False;hon=False;keep=True
    elif stack and i and (w[i-1] in COP or V.get(w[i-1],('',''))[1][:1] in('P','f','s') and x not in('हुए','हुआ','हुई')) and not(x in COP):subj,erg,hon,seen=stack;stack=None
    if re.search('[।?!“”‘’]',pre[i]):stack=None
    if x in('ताकि','यदि','चाहे','तक','जबतक','ऐसा'):mark=True
    if x in('मैं','मैंने','हम','हमने') and not pp(i) and not(x=='हम' and erg and not seen):subj='1';hon=False;erg=x.endswith('ने');seen=not erg
    elif x in('तू','तूने','तुम','तुमने') and not pp(i) and not(x=='तुम' and erg and not seen):subj='2';hon=False;erg=x.endswith('ने');seen=not erg
    elif x=='ने':subj='3';erg=True;hon=True;seen=False
    elif x in('उसने','उन्होंने','जिसने','किसने','जिन्होंने','इसने'):subj='3';erg=True;hon=True;seen=False
    elif x in SUB and not(x in('यह','ये','वह') and i and adj(i-1) and w[i-1] in HON) and not(adj(i) and i+1<n and V.get(w[i+1],('',''))[1]=='C') and not pp(i) and not(x in HON and adj(i) and i+1<n and w[i+1] not in V and w[i+1] not in D and pp(i+1)) and not(x in HON and adj(i) and i+1<n and w[i+1] in HON and pp(i+1)) and not(erg and not seen):subj='3';hon=x in HON;erg=False
    if x=='की' and w[max(0,i-1)]!='ही' and (erg or not(adj(i) and i+1<n and w[i+1] in COP)) and (re.search('[।?!”’;]',gap[i]) or adj(i) and i+1<n and (w[i+1] in COP or w[i+1] in V and V[w[i+1]][0]=='जा')) and i and pre[i].strip()=='':V_=('कर','Pf')
    elif x in('लिए','लिये') and adj(i) and i+1<n and w[i+1] in LG_:V_=('ले','Pp')
    else:V_=None
    if re.search('(ियाँ|एँ|[^म]ें)$',x) and x not in WOM and x not in V and x not in COP and not re.search('(में|उन्हें|हमें|तुम्हें|इन्हें|जिन्हें|नहीं)$',x) and not(adj(i) and i+1<n and w[i+1] in V):inan=True;subj='3';hon=False
    if re.search('(ई|ी)$',x) and x in V and V[x][1][:1]=='P' and i+1<n and w[i+1] in('है','थी') and not erg:inan=True
    if x in('तू','तुम','मैं','हम','वह','वे','यह','कोई','लोग') or x in HON or re.search('[।?!“”‘’;]',pre[i]) and not re.search('(ियाँ|एँ|ें)$',x):inan=False
    if x in('तू','तूने'):tu=True
    elif x in('तुम','तुमने'):tu=False
    if x in POSS and (i==0 or re.search('[,;।:“‘?!]',pre[i]) or w[i-1] in('और','परन्तु','क्योंकि','तब')):subj='3';erg=False;hon=False;seen=True
    if x in('हुए','हुआ','हुई') and i and adj(i-1) and (re.search('(ए|ते|ती|ता)$',w[i-1]) or re.search('[ेाी]$',w[i-1]) and adj(i) and i+1<n and w[i+1] not in V and w[i+1] not in COP and w[i-1] not in('खड़े','खड़ा','खड़ी','इकट्ठे','इकट्ठा','पूरा','पूरी','पूरे','सेना','ऐसा')):R1[i]='';i+=1;continue
    if x in COP:
      if i and adj(i-1) and w[i-1] in('का','की','के','मेरा','मेरी','तेरा','तेरी','उसका','उसकी'):hon=False
      p=subj
      if x=='हूँ':p='1'
      elif x=='हो':
        p='2'
        if not(subj=='2') or (i+1<n and adj(i) and w[i+1] in V and V[w[i+1]][1][0] in 'PHfsOIC'):  # subjunctive/root हो
          nx=w[i+1] if i+1<n and adj(i) else ''
          R1[i]=IR['हो']['root'] if nx in V or nx in('गया','गए','गई') else (IR['हो']['s3'] if subj!='2' else IR['हो']['s2'])
          i+=1;continue
      elif x in('है','था','थी') and p=='1':p='3'
      elif x in('हैं','थे','थीं'):p=subj if subj!='3' else '3p'
      seen=True
      if x=='थी' and p=='3p':p='3'
      if p=='3' and hon and x!='थी' and not(i+1<n and w[i+1]=='कि') and not(i and w[i-1] in('अवश्य','यह','आवश्यक','उचित')):p='3p'
      T=PAS if x[0]=='थ' else PRE
      pv=w[i-1] if i and adj(i-1) else ''
      if pv=='नहीं' and T is PRE:R1[i-1]='';R1[i]=NEGP[Z(p)]
      else:R1[i]=T[Z(p)]
      i+=1;continue
    if V_ or x in V and not(x in D and V[x][1]=='R' and not(x=='जल' and i+1<n and adj(i) and w[i+1] in('रहा','रहे','रही','गया','गई','गए','जाए','जाता','जाती','जाएगा','जाएगी','जाते','उठी','उठा'))):
      r,ty=V_ or V[x];nx=w[i+1] if i+1<n and adj(i) else '';end=not adj(i) or i+1>=n
      nt=V.get(nx,(None,''))
      if nx in('लिए','लिये') and i+2<n and adj(i+1) and w[i+2] in LG_:nt=('ले','Pp')
      if i in ov:r=ov[i]
      if x=='रहे' and nx not in COP and not erg:R1[i]='रहए' if M else 'रहे';i+=1;continue
      if ty[0]=='P' and x in R and nt[0] in('सक','दे','ले','चुक','डाल','रख'):r,ty=x,'R'
      if ty[0]=='P' and x in R and nx in('रहा','रहे','रही'):r,ty=x,'R'
      if ty=='Pp' and x not in('दिखाई',) and nt[0]!='रख' and nx not in COP and nx not in('हुए','हुआ','हुई') and not erg and r not in('हो','जा') and nt[0]!='जा' and (r not in INTR or mark or i and w[i-1]=='न' or subj=='2' and tu):ty='s3'
      if ty=='R' and r in('दे','ले') and end and subj=='3' and (mark or 'कि' in w[max(0,i-8):i]):ty='s3'
      T=R[r]
      if x=='दिखाई' and nt[0]=='दे':R1[i]='';ov[i+1]='दिख';erg=False;i+=1;continue
      if ty=='Pp' and nt[0]=='रह' and r not in INTR:R1[i]=T['pt'];i+=1;continue
      if ty=='Pp' and nt[0]=='रख':R1[i]=T['pt'];i+=1;continue
      if ty[0]=='P' and nx in('हो','हों') and subj!='2':R1[i]=T['pt'] if erg else T['part'];i+=1;continue
      if r=='चल' and x=='चला' and nt[0]=='आ':R1[i]='चल';i+=1;continue
      if ty[0]=='P' and nt[1][:1] in('P','H') and nt[0] not in('हो','कर') and not erg and r!=nt[0]:R1[i]=T['part'];i+=1;continue
      if ty[0] in 'PHfs':seen=True
      if ty[0]=='P' and nt[0]=='कर' and nt[1][0]=='H' and not erg:R1[i]='';ov[i+1]=r;i+=1;continue
      if r=='चल' and ty[0]=='P' and nt[0]=='जा':R1[i]='चल';i+=1;continue
      aux=nx if nx in COP else ''
      if ty[0]=='H' and ty!='H':
        pl=ty in('Hp','Hq')
        if aux and not(nx=='हो' and subj!='2'):
          if nx[0]=='थ':
            p=subj if subj in '12' and not(subj=='1' and 0) else ('3p' if nx in('थे','थीं') or hon else '3')
            R1[i]=T['hb'];R1[i+1]=PAS[Z(p)];i+=2;continue
          p='1' if nx=='हूँ' else '2' if nx=='हो' else (subj if nx=='हैं' and subj!='3' else '3p' if nx=='हैं' else '2' if subj=='2' and ty!='Hf' else '3p' if hon else '3')
          R1[i]=T['h'+Z(p)];R1[i+1]='';i+=2;continue
        if nx in('हुए','हुआ','हुई'):R1[i]=T['ing'];R1[i+1]='';i+=2;continue
        if nx=='ही':R1[i]=T['ing']+' ही';R1[i+1]='';i+=2;continue
        if nx in V or ty=='Hp' and not end:R1[i]=T['ing'];i+=1;continue
        # bare habitual: present after a negative, otherwise conditional
        neg=i and w[i-1] in('नहीं','न')
        R1[i]=T['h'+('3p' if pl and subj=='3' or hon and subj=='3' else subj)] if neg or not re.search('यदि|काश',t) else T['cd'];i+=1;continue
      if ty[0]=='P':
        p=subj if subj in '12' else('3p' if erg or hon or r not in INTR and r not in('हो','जा') or ty in('Pp','Pq') else '3')
        if nx in('हुआ','हुए','हुई'):R1[i]=T['part'];R1[i+1]='';i+=2;continue
        if nt[0]=='जा' or nx in('गया','गए','गई','जाए','जाएगा'):R1[i]=T['part'];i+=1;continue
        if nt[0]=='कर' and nt[1][0]!='P':R1[i]=T['part'];i+=1;continue
        if aux and not(nx=='हो' and subj!='2'):
          q='1' if nx=='हूँ' else '2' if nx=='हो' else p
          tr=erg
          R1[i]=T['pt'] if tr else T['part']
          R1[i+1]=(PAS if nx[0]=='थ' else PRE)[Z(q)];i+=2;continue
        if r=='रह' and i and adj(i-1) and w[i-1] in V and V[w[i-1]][1]=='R': # progressive
          pass
        if nx and nx not in V and nx not in D and ty in('Pp',) and not end and pre[i].strip()=='' and not erg and subj=='3' and F.get(nx,0)>0 and nx not in COP and 0:
          R1[i]=T['part'];i+=1;continue
        R1[i]=T['p'+Z(p)];i+=1;continue
      if ty=='R':
        if nx in('रहा','रहे','रही'):
          a2=w[i+2] if i+2<n and adj(i+1) else ''
          if a2 in('होगा','होंगे','होगी','हो','हों'):R1[i]=T['root'];R1[i+1]='रहल';i+=2;continue
          if a2 in COP:
            q='1' if a2=='हूँ' else '2' if a2=='हो' else subj if subj=='2' or a2 in('हैं','थे','था') and subj=='1' else '3p' if a2 in('हैं','थे','थीं') or hon else '3'
            if 1:R1[i]=T['root'];R1[i+1]='रहल';R1[i+2]=(PAS if a2[0]=='थ' else PRE)[Z(q)]
            i+=3;continue
        if (nx=='के' or nx=='करके') and r not in NR:
          R1[i]=T['cj'];R1[i+1]='';i+=2;continue
        if r in NR and (nx in POST or nx=='करके'):R1[i]=noun(x);i+=1;continue
        if end and (r not in NR or pre[i].strip()==''):R1[i]=T['s2'];i+=1;continue
        R1[i]=T['root'];i+=1;continue
      if ty=='I':
        if nt[0] in('चाह','पड़') or nx in('चाहिए','चाहिये','है','था','होगा','चाहता','चाहते','चाहा') :R1[i]=T['want'] if nt[0]=='चाह' or nx in('चाहता','चाहते','चाहा') else T['need'];i+=1;continue
        if (end or nx=='और') and (subj=='2' or re.search('तू|तेर|तुम|तुझ|हे |अपन',t) and nx!='है' or i and w[i-1] in('न','मत','नहीं')) and x.endswith('ना'):R1[i]=T['im'];i+=1;continue
        R1[i]=T['inf'];i+=1;continue
      if ty=='O':R1[i]=T['obl'] if pp(i) or nx=='का' else T['o2'];i+=1;continue
      if ty=='C':R1[i]=T['cj'];i+=1;continue
      if ty[0]=='W':R1[i]=T['o2']+(('बलासब' if ty=='Wo' else 'बाली' if ty=='Wf' else 'बला') if M else ('वालन' if ty=='Wo' else 'वाली' if ty=='Wf' else 'वाला'));i+=1;continue
      if ty[0]=='f':
        q=ty[1:]
        if q=='3' and subj=='2':q='2'
        elif q=='3' and hon and not x.endswith('ी'):q='3p'
        elif q=='3p' and subj=='1':q='1'
        elif q=='3p' and subj=='2':q='2'
        R1[i]=T['f'+Z(q)];i+=1;continue
      if ty[0]=='s':
        q=ty[1:]
        if q=='3' and subj=='2':q='2'
        elif q=='3p' and subj=='1':q='1'
        elif q=='3p' and subj=='2':q='2'
        R1[i]=T['s'+q];i+=1;continue
    if x=='आप' and i and w[i-1] in('वह','वे','मैं','तू','यीशु','यहोवा','परमेश्वर','हम','तुम','राजा'):R1[i]='स्वयं' if M else 'खुद'
    elif x in('हुआ','हुए','हुई') and 0:pass
    elif x=='उत्तर' and not(i+1<n and (V.get(w[i+1],('',))[0]=='दे' or w[i+1] in('में','न','नहीं','के')) or i+2<n and w[i+2] in('दिया','देकर','देने')):R1[i]='उत्तर'
    elif x=='वह' and i and w[i-1] in('उसने','मैंने','तूने'):R1[i]='ओएह' if M else 'ओही'
    elif x=='तुम' and pp(i):R1[i]='अहाँसब' if M else 'तोहनी'
    elif M and x=='कोई' and adj(i) and i+1<n and w[i+1] not in V and w[i+1] not in COP and w[i+1] not in POST and w[i+1] not in('नहीं','न','भी','मत','और','उस','उसे','उसको','उनको','उन्हें','मुझे','तुझे','उसके','उसकी','उसका','मेरे','तेरे','अपने','अपनी','अपना','मनुष्य','पुरुष','जो','इस','यह','किसी','व्यक्ति','तुम्हें','हमें','उनके','तो','मेरी','तेरी','ऐसा','एक','तुम','हम','मेरा','ही'):R1[i]='कोनो'
    elif x in('ये','वे') and nx_(w,gap,i):R1[i]='ई' if x=='ये' else 'ओ' if M else 'ऊ'
    elif x.endswith('ों') and i+1<n and adj(i) and w[i+1]=='ने' and len(x)>3:R1[i]=noun(x)
    elif x.endswith('ओं') and i+1<n and adj(i) and w[i+1]=='ने':R1[i]=noun(x)
    elif x=='पर' and (re.search('[,;।:“‘?!”’]',pre[i]) or i==0):R1[i]='मुदा' if M else 'बाकि'
    elif x=='और' and not(i and pre[i].strip()=='') :R1[i]='आ' if M else 'आउर'
    elif x in('है',):R1[i]=PRE['3']
    else:R1[i]=noun(x)
    i+=1
  s='';pos=0
  for m,r in zip(tk,R1):s+=t[pos:m.start()]+(r if r is not None else m[0]);pos=m.end()
  s+=t[pos:]
  for k,b in enumerate(hold):s=s.replace(chr(0xe000+k),b)
  s=s.replace('_',' ')
  s=re.sub(' +',' ',s);s=re.sub(' ([,।;?!”’])',r'\1',s);s=re.sub('([“‘]) ',r'\1',s)
  s=re.sub(r'(?:^|(?<=[\s“‘]))\+',' +',s);s=re.sub(' +',' ',s)
  for a,b in FIX:s=re.sub(a,b,s)
  s=re.sub(r' \+(?=\S)','',s);s=s.replace(' + ',' ').replace('+','')
  if M:s=re.sub('ाई(?![ँ-ॣ])|ाई(?=क|मे|स|के|पर)','ाइ',s.replace('ँ','ं'))
  return re.sub(' +',' ',s).strip()
FIX=[('(दू|एक)टा (हजार|सय|लाख|करोड़)',r'\1 \2'),('(दू|ए)गो (हजार|सौ|लाख|करोड़)',lambda m:('दू ' if m[1]=='दू' else 'एक ')+m[2])]+[(r'(हमर|अपन) \+क (लेल|संग|दिस|विषयमे)',r'\1 \2'),(r'(हमर) लेल',r'हमरा लेल'),(r'(ओक|एक|जेक|केक)र लेल',r'\1रा लेल'),(r'(हमर|ओकर|एकर|जेकर|केकर|अपन) लग',r'\1ा लग'),(r'(अपन|हमर|ओकर) (\+मे|\+पर|\+के)(?![\u0900-\u0963])',r'\1ा \2'),(r'(अपन|हमर) स\'',r'\1ास\''),(r'\+क \+क','+क')] if M else [('के के ','के '),(r'(हमर|तोर|ओकर|एकर|जेकर|केकर|अपन) के (लागी|भीर|साथे|तरफ|जईसन)',r'\1 \2'),(r'(हमर|तोर|ओकर|एकर|जेकर|केकर|अपन) (लागी|भीर|साथे|तरफ|जईसन|में|पर|से|के)(?![\u0900-\u0963])',r'\1ा \2')]
def book(c):return [[conv(v) if v and v!='<range>' else v for v in ch] for ch in c]
if __name__=='__main__':
  d=json.load(open('/home/user/bible-translations/existing/hi/IRVHIN.json'))['books']
  if len(sys.argv)>2:
    for a in sys.argv[2:]:
      b,r=a.rsplit(' ',1);c,vs=r.split(':');p,q=(vs.split('-')+[vs])[:2]
      for k in range(int(p),int(q)+1):
        if '-h' in sys.argv:print('  ',d[b][int(c)-1][k-1])
        print(k,conv(d[b][int(c)-1][k-1]))
    sys.exit()
  from multiprocessing import Pool
  T=json.load(open('/home/user/bible-translations/existing/'+('mai/MAIERV' if M else 'mag/MAGERV')+'.json'))['books']
  bs=[b for b in d if b not in T]
  with Pool(4) as pool:o=dict(zip(bs,pool.map(book,[d[b] for b in bs],chunksize=1)))
  json.dump(o,open(H+LG+'.json','w'),ensure_ascii=False)
  print(len(o),sum(len(c) for b in o.values() for c in b))
