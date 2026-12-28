"""Riveduta (1927, Italian) -> Sicilian (scn) / Neapolitan (nap): word list, verb tables, sound rules"""
import json,re,sys,collections
import an
SRC=json.load(open('/root/w/x-bibles-now/it.json'))['v']
L='A-Za-zÀ-ÖØ-öø-ÿ';V='aeiouàèéìíòóùú'
FORM=an.FORM;NOUN=set(an.NOUN)
# ---- names: words that are nearly always written with a capital inside a sentence
CAP=collections.Counter();LOW=collections.Counter()
for b in SRC.values():
  for c in b:
    for v in c:
      for m in re.finditer(f'(^|.)( ?)([{L}]+)',v):pass
      for m in re.finditer(f'([{L}]+)',v):
        w=m[1];pre=v[:m.start()]
        if w[0].isupper():
          if re.search(f'[{L},;’] ?$',pre) and pre:CAP[w.lower()]+=1
        else:LOW[w]+=1
NAME={w for w in CAP if CAP[w]>LOW[w] and w not in('eterno','iddio','dio','signore','spirito')}
def red(s,code):
  "unstressed stem vowels"
  if code=='scn':return s.translate(str.maketrans('eoèéòóàìù','iuiiuuaiu'))
  return s.translate(str.maketrans('oòóàìùèé','uuuaiuee'))
# ---- sound rules for words outside the lists
ANTE=re.compile('(bil[ei]|evol[ei]|issim[oaie]|[^r]ic[oai]|ich[ei]|[^t]id[oaie]|[^u]ol[oaie]|[td]in[ei]|gin[ei]|ier[oa]no|er[oaie]|im[oaie]|if[ae]r[oaie]|udin[ei]|ian[oa]|es?im[oaie])$')
def phon(w,code):
  if w in NAME:return w
  fin=w[-1] in 'àèéìòùó'
  if code=='scn':
    s=w
    for a,b in(('zion([ei])$',r'zzion\1'),('ezza$','izza'),('ezze$','izzi'),('([^i])or([ei])$',r'\1ur\2'),('os([oaie])$',r'us\1'),('([^i])on([ei])$',r'\1un\2'),('ier([oaie])$',r'er\1'),('gli(?=[aou])','gghi'),('gli','gghi'),('gl(?=[ei])','ggh'),('ll([oaie])$',r'dd\1'),('nd','nn'),('mb','mm'),('^pi(?=[aeou])','chi'),('^fi(?=[aeou])','ci'),('uo','o'),('^in(?=[^aeiou])','n'),('^im(?=[pmb])','m'),('^es(?=[^aeiou])','s'),('bil([ei])$',r'bbil\1'),('zi(?=[ao])',r'zzi'),('nzz','nz'),('zzz','zz'),('^ri','ri'),('l(?=[cpfvgm][aeiour])','r')):s=re.sub(a,b,s)
    vs=[m.start() for m in re.finditer('[aeiouàèéìòù]',s)]
    # merge glide i/u + vowel
    vs=[p for p in vs if not(s[p] in 'iu' and p+1<len(s) and s[p+1] in V and p+1<len(s))]
    if not vs:return s
    if fin:k=len(vs)-1
    else:k=len(vs)-(3 if ANTE.search(w) and len(vs)>2 else 2)
    k=max(k,0);o=list(s)
    for n,p in enumerate(vs):
      if n!=k or len(vs)==1:o[p]={'e':'i','o':'u'}.get(o[p],o[p])
    return ''.join(o)
  s=w
  for a,b in(('zion[ei]$',lambda m:'zione' if m[0][-1]=='e' else 'ziune'),('([^i])on(i)$',r'\1un\2'),('or(i)$',r'ur\1'),('os([oi])$',r'us\1'),('ell([oi])$',r'iell\1'),('nd','nn'),('mb','mm'),('^pi(?=[aeou])','chi'),('^fi(?=[aeou])','sci'),('ns','nz'),('^in(?=[^aeiou])','n'),('^im(?=[pmb])','m'),('^gi(?=[ou])','j'),('uol','ol'),('ment([oi])$',r'mient\1'),('bil([ei])$',r'bbel\1'),('^b(?=[aeou])','b')):s=re.sub(a,b,s)
  vs=[m.start() for m in re.finditer('[aeiouàèéìòù]',s)]
  vs=[p for p in vs if not(s[p] in 'iu' and p+1<len(s) and s[p+1] in V)]
  if not vs:return s
  k=len(vs)-1 if fin else len(vs)-(3 if ANTE.search(w) and len(vs)>2 else 2)
  o=list(s)
  for n,p in enumerate(vs):
    if n<k and o[p]=='o':o[p]='u'
  if len(vs)>1 and o[-1]=='i':o[-1]='e'
  return ''.join(o)
# ---- lexicon
LEX={'scn':{},'nap':{}};FORCE=set()
for ln in open('/root/w/ital/lex.txt'):
  if ln[0]=='#' or '|' not in ln:continue
  a,s,n=ln.rstrip('\n').split('|');A=a.split()
  one=len(A)==1
  S=[s] if one else s.split();N=[n] if one else n.split()
  if len(S)!=len(A) or len(N)!=len(A):print('LEX?',ln.strip(),file=sys.stderr);continue
  for x,y,z in zip(A,S,N):
    st=x.endswith('*');x=x.rstrip('*')
    LEX['scn'].setdefault(x,y);LEX['nap'].setdefault(x,z)
    if x in FORM and not st:FORCE.add(x)
    if st:NOUN.add(x)
FORCE-={'è'}
VL={}
for ln in open('/root/w/ital/verbs.txt'):
  if ln[0]=='#' or '|' not in ln:continue
  a,s,n=ln.strip().split('|')
  for x in a.replace('*','').split():VL[x]=(s.replace('’',''),n.replace('’',''))
VL['udire']=VL['sentire']=('sent i','sent i');VL['ascoltare']=('ascut a','ascot a');VL['radunare']=VL['adunare']=VL['raunare']=('junt a','raun a')
VL['peccare']=('pecc a','pecc a');VL['abitare']=VL['dimorare']=('abbit a','abbit a');VL['saziare']=('sazi a','sazi a');VL['soffiare']=('ciusci a','sciusci a');VL['accendere']=('addum a','appicci a');VL['sciogliere']=('sciogghi i','scigli e')
VL['raccogliere']=VL['cogliere']=('ricogghi i','accogli e');VL['accogliere']=('accogghi i','accogli e');VL['soffrire']=VL['patire']=('pat s','pat s');VL['giacere']=('curc a','cucc a')
SP={k:{} for k in('scn','nap')}
def sp(code,inf,**k):SP[code][inf]={t:(v.split('/') if '/' in v else [v]) for t,v in k.items()}
sp('scn','essere',p='sugnu/si/è/semu/siti/sunnu',i='era/eri/era/èramu/eravu/eranu',r='fui/fusti/fu/fumu/fùstivu/foru',f='sarò/sarai/sarà/saremu/sariti/sarannu',j='fussi/fussi/fussi/fùssimu/fùssivu/fùssiru',s='sia/sia/sia/semu/siati/sianu',g='essennu',n='essiri',m='sii',w='siri')
sp('nap','essere',p='songo/si’/è/simmo/site/songo',i='ero/ire/era/éramo/íreve/erano',r='fuje/fuste/fuje/fujemo/fústeve/fujeno',f='sarraggio/sarraje/sarrà/sarrammo/sarrate/sarranno',c='sarria/sarrisse/sarria/sarríamo/sarrísseve/sarriano',j='fosse/fusse/fosse/fóssemo/fússeve/fossero',s='sia/sia/sia/simmo/site/siano',g='essenno',n='essere',m='sii')
sp('scn','avere',p='haiu/hai/havi/avemu/aviti/hannu',i='avìa/avivi/avìa/avìamu/avìavu/avìanu',r='appi/avisti/appi/àppimu/avìstivu/àppiru',f='avrò/avrai/avrà/avremu/avriti/avrannu',j='avissi/avissi/avissi/avìssimu/avìssivu/avìssiru',s='haiu/hai/havi/avemu/aviti/hannu',g='avennu',n='aviri',m='avi')
sp('nap','avere',p='aggio/haje/ha/avimmo/avite/hanno',i='avevo/avive/aveva/avévamo/avíveve/avevano',r='avette/aviste/avette/avéttemo/avísteve/avettero',f='avarraggio/avarraje/avarrà/avarrammo/avarrate/avarranno',c='avarria/avarrisse/avarria/avarríamo/avarrísseve/avarriano',j='avesse/avisse/avesse/avéssemo/avísseve/avessero',s='aggio/haje/ha/avimmo/avite/hanno',g='avenno',n='avé',m='abbi')
sp('scn','fare',p='fazzu/fai/fa/facemu/faciti/fannu',i='facìa/facivi/facìa/facìamu/facìavu/facìanu',r='fici/facisti/fici/fìcimu/facìstivu/fìciru',f='farrò/farrai/farrà/farremu/farriti/farrannu',j='facissi/facissi/facissi/facìssimu/facìssivu/facìssiru',s='fazzu/fai/fa/facemu/faciti/fannu',g='facennu',n='fari',m='fa')
sp('nap','fare',p='faccio/faje/fa/facimmo/facite/fanno',i='facevo/facive/faceva/facévamo/facíveve/facevano',r='facette/faciste/facette/facéttemo/facísteve/facettero',f='farraggio/farraje/farrà/farrammo/farrate/farranno',c='farria/farrisse/farria/farríamo/farrísseve/farriano',j='facesse/facisse/facesse/facéssemo/facísseve/facessero',s='faccio/faje/fa/facimmo/facite/fanno',g='facenno',n='fà',m='fa’')
sp('scn','dire',p='dicu/dici/dici/dicemu/diciti/dìcinu',i='dicìa/dicivi/dicìa/dicìamu/dicìavu/dicìanu',r='dissi/dicisti/dissi/dìssimu/dicìstivu/dìssiru',f='dirrò/dirrai/dirrà/dirremu/dirriti/dirrannu',j='dicissi/dicissi/dicissi/dicìssimu/dicìssivu/dicìssiru',s='dicu/dici/dici/dicemu/diciti/dìcinu',g='dicennu',n='diri',m='dì')
sp('nap','dire',p='dico/dice/dice/dicimmo/dicite/diceno',i='dicevo/dicive/diceva/dicévamo/dicíveve/dicevano',r='dicette/diciste/dicette/dicéttemo/dicísteve/dicettero',f='diciarraggio/diciarraje/diciarrà/diciarrammo/diciarrate/diciarranno',c='diciarria/diciarrisse/diciarria/diciarríamo/diciarrísseve/diciarriano',j='dicesse/dicisse/dicesse/dicéssemo/dicísseve/dicessero',s='dico/dice/dice/dicimmo/dicite/diceno',g='dicenno',n='dicere',m='dì')
sp('scn','dare',p='dugnu/duni/duna/damu/dati/dùnanu',i='dava/davi/dava/dàvamu/dàvavu/dàvanu',r='desi/dasti/desi/dèsimu/dàstivu/dèsiru',f='darò/darai/darà/daremu/dariti/darannu',j='dassi/dassi/dassi/dàssimu/dàssivu/dàssiru',s='dugnu/duni/duna/damu/dati/dùnanu',g='dannu',n='dari',m='duna')
sp('nap','dare',p='dongo/daje/dà/dammo/date/danno',i='devo/dive/deva/dévamo/díveve/devano',r='dette/diste/dette/déttemo/dísteve/dettero',f='darraggio/darraje/darrà/darrammo/darrate/darranno',c='darria/darrisse/darria/darríamo/darrísseve/darriano',j='desse/disse/desse/déssemo/dísseve/dessero',s='dongo/daje/dà/dammo/date/danno',g='danno',n='dà',m='dà')
sp('scn','stare',p='staiu/stai/sta/stamu/stati/stannu',i='stava/stavi/stava/stàvamu/stàvavu/stàvanu',r='stesi/stasti/stesi/stèsimu/stàstivu/stèsiru',f='starò/starai/starà/staremu/stariti/starannu',j='stassi/stassi/stassi/stàssimu/stàssivu/stàssiru',s='staiu/stai/sta/stamu/stati/stannu',g='stannu',n='stari',m='sta')
sp('nap','stare',p='stongo/staje/sta/stammo/state/stanno',i='stevo/stive/steva/stévamo/stíveve/stevano',r='stette/stiste/stette/stéttemo/stísteve/stettero',f='starraggio/starraje/starrà/starrammo/starrate/starranno',j='stesse/stisse/stesse/stéssemo/stísseve/stessero',s='stongo/staje/sta/stammo/state/stanno',g='stanno',n='stà',m='sta’')
sp('scn','andare',p='vaju/vai/va/jemu/jiti/vannu',i='jìa/jivi/jìa/jìamu/jìavu/jìanu',r='jivi/jisti/jìu/jemu/jìstivu/jeru',f='jirò/jirai/jirà/jiremu/jiriti/jirannu',j='jissi/jissi/jissi/jìssimu/jìssivu/jìssiru',s='vaju/vai/va/jemu/jiti/vannu',g='jennu',n='jiri',m='va')
sp('nap','andare',p='vaco/vaje/va/jammo/jate/vanno',i='jevo/jive/jeva/jévamo/jíveve/jevano',r='jette/jiste/jette/jéttemo/jísteve/jettero',f='jarraggio/jarraje/jarrà/jarrammo/jarrate/jarranno',j='jesse/jisse/jesse/jéssemo/jísseve/jessero',s='vaco/vaje/va/jammo/jate/vanno',g='jenno',n='jì',m='va’')
sp('scn','venire',p='vegnu/veni/veni/vinemu/viniti/vènunu',i='vinìa/vinivi/vinìa/vinìamu/vinìavu/vinìanu',r='vinni/vinisti/vinni/vìnnimu/vinìstivu/vìnniru',f='vinirò/vinirai/vinirà/viniremu/viniriti/vinirannu',j='vinissi/vinissi/vinissi/vinìssimu/vinìssivu/vinìssiru',s='vegnu/veni/veni/vinemu/viniti/vènunu',g='vinennu',n='viniri',m='veni')
sp('nap','venire',p='vengo/viene/vene/venimmo/venite/veneno',i='venevo/venive/veneva/venévamo/veníveve/venevano',r='venette/veniste/venette/venéttemo/venísteve/venettero',f='venarraggio/venarraje/venarrà/venarrammo/venarrate/venarranno',j='venesse/venisse/venesse/venéssemo/venísseve/venessero',s='vengo/viene/vene/venimmo/venite/veneno',g='venenno',n='venì',m='viene')
sp('scn','potere',p='pozzu/poi/pò/putemu/putiti/ponnu',i='putìa/putivi/putìa/putìamu/putìavu/putìanu',r='potti/putisti/potti/pòttimu/putìstivu/pòttiru',f='putrò/putrai/putrà/putremu/putriti/putrannu',j='putissi/putissi/putissi/putìssimu/putìssivu/putìssiru',s='pozzu/poi/pozza/putemu/putiti/pozzanu',g='putennu',n='putiri')
sp('nap','potere',p='pozzo/puó/pò/putimmo/putite/ponno',i='putevo/putive/puteva/putévamo/putíveve/putevano',r='putette/putiste/putette/putéttemo/putísteve/putettero',f='putarraggio/putarraje/putarrà/putarrammo/putarrate/putarranno',j='putesse/putisse/putesse/putéssemo/putísseve/putessero',s='pozzo/puozze/pozza/putimmo/putite/pozzano',g='putenno',n='puté')
sp('scn','volere',p='vogghiu/voi/voli/vulemu/vuliti/vonnu',i='vulìa/vulivi/vulìa/vulìamu/vulìavu/vulìanu',r='vosi/vulisti/vosi/vòsimu/vulìstivu/vòsiru',f='vurrò/vurrai/vurrà/vurremu/vurriti/vurrannu',j='vulissi/vulissi/vulissi/vulìssimu/vulìssivu/vulìssiru',s='vogghiu/voi/vogghia/vulemu/vuliti/vonnu',g='vulennu',n='vuliri')
sp('nap','volere',p='voglio/vuó/vò/vulimmo/vulite/vonno',i='vulevo/vulive/vuleva/vulévamo/vulíveve/vulevano',r='vulette/vuliste/vulette/vuléttemo/vulísteve/vulettero',f='vularraggio/vularraje/vularrà/vularrammo/vularrate/vularranno',c='vurria/vurrisse/vurria/vurríamo/vurrísseve/vurriano',j='vulesse/vulisse/vulesse/vuléssemo/vulísseve/vulessero',s='voglio/vuó/voglia/vulimmo/vulite/vonno',g='vulenno',n='vulé')
sp('scn','sapere',p='sacciu/sai/sapi/sapemu/sapiti/sannu',i='sapìa/sapivi/sapìa/sapìamu/sapìavu/sapìanu',r='sappi/sapisti/sappi/sàppimu/sapìstivu/sàppiru',f='saprò/saprai/saprà/sapremu/sapriti/saprannu',j='sapissi/sapissi/sapissi/sapìssimu/sapìssivu/sapìssiru',s='sacciu/sai/sapi/sapemu/sapiti/sannu',g='sapennu',n='sapiri')
sp('nap','sapere',p='saccio/saje/sape/sapimmo/sapite/sanno',i='sapevo/sapive/sapeva/sapévamo/sapíveve/sapevano',r='sapette/sapiste/sapette/sapéttemo/sapísteve/sapettero',f='saparraggio/saparraje/saparrà/saparrammo/saparrate/saparranno',j='sapesse/sapisse/sapesse/sapéssemo/sapísseve/sapessero',s='saccio/saje/sape/sapimmo/sapite/sanno',g='sapenno',n='sapé')
sp('scn','vedere',p='vidu/vidi/vidi/videmu/viditi/vìdinu',r='vitti/vidisti/vitti/vìttimu/vidìstivu/vìttiru')
sp('nap','vedere',p='veco/vide/vede/vedimmo/vedite/vedeno',f='vedarraggio/vedarraje/vedarrà/vedarrammo/vedarrate/vedarranno',n='vedé')
VL['vedere']=('vid i','ved E')
sp('nap','tenere',p='tengo/tiene/tene/tenimmo/tenite/teneno')
sp('scn','mettere',r='misi/mittisti/misi/mìsimu/mittìstivu/mìsiru');SP['scn']['porre']=SP['scn']['mettere']
sp('scn','tenere',p='tegnu/teni/teni/tinemu/tiniti/tènunu',r='tinni/tinisti/tinni/tìnnimu/tinìstivu/tìnniru')
SP['scn']['dovere']={t:[x+' a' for x in SP['scn']['avere'][t]] for t in 'p i r f j s g'.split()}
SP['nap']['dovere']={t:[x+' ’a' for x in SP['nap']['avere'][t]] for t in 'p i r f c j s g'.split()}
SP['scn']['dovere']['n']=['aviri a'];SP['nap']['dovere']['n']=['avé ’a'];SP['scn']['dovere']['p'][2]='havi a'
E_={('scn','a'):dict(p='u i a amu ati anu',i='ava avi ava àvamu àvavu àvanu',r='ai asti au amu àstivu aru',f='irò irai irà iremu iriti irannu',j='assi assi assi àssimu àssivu àssiru',g='annu',n='ari',m='a'),
('scn','i'):dict(p='u i i emu iti inu',i='ìa ivi ìa ìamu ìavu ìanu',r='ivi isti ìu emu ìstivu eru',f='irò irai irà iremu iriti irannu',j='issi issi issi ìssimu ìssivu ìssiru',g='ennu',n='iri',m='i'),
('nap','a'):dict(p='o e a ammo ate ano',i='avo ave ava àvamo àveve avano',r='aje aste aje ajemo àsteve ajeno',f='arraggio arraje arrà arrammo arrate arranno',c='arria arrisse arria arríamo arrísseve arriano',j='asse asse asse àssemo àsseve assero',g='anno',n='à',m='a'),
('nap','e'):dict(p='o e e immo ite eno',i='evo ive eva évamo íveve evano',r='ette iste ette éttemo ísteve ettero',f='arraggio arraje arrà arrammo arrate arranno',c='arria arrisse arria arríamo arrísseve arriano',j='esse isse esse éssemo ísseve essero',g='enno',n='ere',m='e')}
E_['nap','E']=dict(E_['nap','e'],n='é');E_['nap','i']=dict(E_['nap','e'],n='ì')
def stem(inf,code):
  if inf in VL:return VL[inf][0 if code=='scn' else 1].split()
  c=inf[-3];st=inf[:-3]
  if inf.endswith('rre'):st=inf[:-3]+('c' if inf[-4]=='u' else 'n');c='e'
  s=phon(st+('are' if c=='a' else 'a' if 0 else 'ere'),code)
  s=re.sub('[ae]r[ei]$|[ei]r[ei]$','',phon(st+'are',code)) if c=='a' else re.sub('[eia]r[ei]$','',phon(st+'ere',code))
  if s.endswith('i') and c!='a':s=s
  if code=='scn':
    # keep original vowel of last stem syllable for strong forms
    q=re.sub('[^aeiou]','',st)
  cl='a' if c=='a' else 's' if inf in an.ISC and c=='i' else 'i' if code=='scn' or c=='i' else 'e'
  return [s,cl]
def join(s,e,cl):
  if not e:return s
  f=e[0] in 'eiìèéí'
  if cl=='a':
    if s[-1] in 'cg' and s[-2:]!='ch' and f:return s+'h'+e
    if s.endswith('i') and e[0] in 'iìí':return s[:-1]+e
  else:
    if s[-1]=='i' and e[0] in 'iìí':return s[:-1]+e
    if s[-1]=='i' and s[-2:-1] in('l','c','g','h') and e[0] in 'eé' :return s+e if s[-2]=='h' or s[-2]=='l' else s[:-1]+e
  return s+e
def verb(inf,t,n,code):
  S=SP[code].get(inf,{})
  if t=='n':
    if 'n' in S:return S['n'][0]
  if t in S:return S[t][min(n,len(S[t])-1)]
  if t=='c' and code=='scn':return verb(inf,'j',n,code)
  if t=='s' :return verb(inf,'p',n,code)
  if t=='m' and 'p' in S:return S['p'][1]
  s,cl=stem(inf,code);isc=cl=='s'
  if isc:cl='i'
  e=E_[code,cl]
  if t not in e:return None
  E=e[t].split();e=E[min(n,len(E)-1)]
  strong=(t=='p' and n in(0,1,2,5)) or t=='m' or (t=='n' and code=='nap' and cl=='e')
  if isc and strong and t!='n':
    s=red(s,code)+'isc';
    if code=='scn' and n==0 and t=='p':e='iu'
  elif not strong:
    s=red(s,code)
  else:s=s
  if strong and code=='scn' and n==5 and re.search('[àìùèò]',s) is None:pass
  return join(s,e,cl)
def part(inf,end,code):
  s,cl=stem(inf,code);s=red(s,code)
  b={'a':'at','i':'ut','s':'ut','e':'ut','E':'ut'}[cl]
  if s.endswith('i') and b=='ut' and s[-2:-1] in 'cg':s=s
  return s+b+({'o':'u','a':'a','i':'i','e':'i'} if code=='scn' else {'o':'o','a':'a','i':'e','e':'e'})[end]
PP={}
for inf,c in an.allc.items():
  st=inf[:-3]
  if inf.endswith('rre'):continue
  b=st+{'a':'at','e':'ut','i':'it'}[inf[-3]]
  for e in 'oaie':
    if b+e in an.F:PP.setdefault(b+e,(inf,e))
IPP='corso:correre|chiesto:chiedere|acceso:accendere|spento:spegnere|letto:leggere|difeso:difendere|offeso:offendere|disteso:stendere|steso:stendere|sparso:spargere|sommerso:sommergere|condotto:condurre|ridotto:ridurre|distrutto:distruggere|arso:ardere|promesso:promettere|permesso:permettere|commesso:commettere|risorto:risorgere|sorto:sorgere|giunto:giungere|aggiunto:aggiungere|unto:ungere|cinto:cingere|tinto:tingere|pianto:piangere|spinto:spingere|respinto:respingere|vissuto:vivere|percosso:percuotere|mosso:muovere|diviso:dividere|deciso:decidere|rivolto:rivolgere|volto:volgere|avvolto:avvolgere|bevuto:bere|tratto:trarre|nascosto:nascondere|sconfitto:sconfiggere|trafitto:trafiggere|afflitto:affliggere|crocifisso:crocifiggere|sofferto:soffrire|spezzato:spezzare|compiuto:compiere|empiuto:empire|riempito:riempire|morto:morire'
for x in IPP.split('|'):
  p,inf=x.split(':')
  for e in 'oaie':
    if p[:-1]+e in an.F and p[:-1]+e not in LEX['scn']:PP[p[:-1]+e]=(inf,e)
for x in('stretto','cognato','mercato','prato','marito','vestito','convito','lato','fiato','mandato','soldato','trattato','potestà','vita','fatica','muto','tributo','minuto','statuto','saluto','aiuto','rifiuto','liquida','strada','senato'):PP.pop(x,None)
# ---- function words
ART={'il':'M','lo':'M','l’':'L','la':'F','i':'P','gli':'P','gl’':'P','le':'P','li':'P'}
A={'scn':{'M':'lu','F':'la','P':'li','L':'l’'},'nap':{'M':'’o','F':'’a','P':'’e','L':'ll’'}}
PRE={}
for p,fs in {'di':'del dello della dei de’ degli degl’ delle dell’','a':'al allo alla ai a’ agli agl’ alle all’','da':'dal dallo dalla dai da’ dagli dagl’ dalle dall’','in':'nel nello nella nei ne’ negli negl’ nelle nell’','su':'sul sullo sulla sui su’ sugli sugl’ sulle sull’','con':'col collo colla coi co’ cogli cogl’ colle coll’'}.items():
  for f,g in zip(fs.split(),'MMFPPPPPL'):PRE[f]=(p,g)
for k in('collo','colle'):PRE.pop(k,None)
PR={'scn':{'di':'di','a':'a','da':'di','in':'nta','su':'supra','con':'cu','per':'pi'},'nap':{'di':'’e','a':'a','da':'da','in':'dint’','su':'ncopp’','con':'cu','per':'pe'}}
def prep(p,g,code):
  a=A[code][g]
  if code=='scn':return PR['scn'][p]+' '+a
  if p=='di':return "d’"+a if g!='L' else '\2e ll’'
  if p in('in','su'):return PR['nap'][p]+('a ' if g=='L' else 'a ')+a
  return PR['nap'][p]+' '+a
CLI={'scn':dict(mi='mi',ti='ti',si='si',ci='nni',vi='vi',lo='lu',la='la',li='li',le='li',gli='ci',ne='nni'),'nap':dict(mi='me',ti='te',si='se',ci='ce',vi='ve',lo='’o',la='’a',li='’e',le='’e',gli='lle',ne='ne')}
DAT={'dire','dare','rispondere','parlare','fare','domandare','mandare','mostrare','porre','mettere','ordinare','comandare','recare','portare','rendere','annunziare'}
EL={'d’':'di','m’':'mi','t’':'ti','s’':'si','v’':'vi','c’':'ci','n’':'ne','ch’':'che','quand’':'quando','com’':'come','anch’':'anche','ond’':'onde','dov’':'dove','perch’':'perché','poich’':'poiché','quant’':'quanto','un’':'una','quest’':'questo','quell’':'quello','tutt’':'tutto','nessun’':'nessuno','alcun’':'alcuno','mentr’':'mentre','ov’':'ove','nient’':'niente','sant’':'santo','grand’':'grande','senz’':'senza','bell’':'bello','cos’':'cosa','finch’':'finché','fors’':'forse','affinch’':'affinché','ogn’':'ogni','neppur’':'neppure','po’':'poco','quarant’':'quaranta','buon’':'buona','se’':'sei','fe’':'fe’','que’':'quei','be’':'bei','di’':'di’','to’':'to’','mezz’':'mezzo','ciascun’':'ciascuno','giacch’':'giacché','purch’':'purché','bench’':'benché','null’':'nulla','allor’':'allora','ancor’':'ancora','altr’':'altro','pover’':'povero','trent’':'trenta','cinquant’':'cinquanta','ventun’':'ventuno','vent’':'venti','prim’':'primo','eccol’':'ecco','sott’':'sotto','contr’':'contro','sopr’':'sopra','tropp’':'troppo','qualcun’':'qualcuno','quattr’':'quattro'}
VOWEL='aeiouàèéìíòóùúAEIOUÀÈÉÌÍÒÓÙÚ'
KIN=set('padre madre fratello fratelli sorella moglie marito figlio figlia figliuolo figliuola suocero suocera nonno zio nipote nuora genero servo'.split())
FULL={}
def norm(w):
  "restore dropped final vowels: figliuol, signor, veder, son"
  if w in('un','del','al','dal','nel','sul','col','il','con','per','non') or w in LEX['scn'] or w in FORM or w in PP or w in NAME or w in PRE or w in ART:return w
  if w[-1] in 'lrnm':
    for e in 'oe':
      if w+e in an.F:return w+e
  return w
DET=set(ART)|set(PRE)|{'un','una','uno','questo','questa','questi','queste','quel','quella','quei','quelle','quegli','mio','mia','tuo','tua','suo','sua','miei','tuoi','suoi','nostro','nostra','vostro','vostra','ogni','di','per','in','con','da','a','ad','gran','grande','senza','altro','altra','alcun','alcuna','molti','molte','tutte','due','tre','mie','tue','sue','nostri','vostri','qual','quale','loro'}
CLW=set(CLI['scn'])
def encl(w):
  m=re.fullmatch('(.+?)(glielo|gliela|glieli|gliele|gliene|(?:me|te|se|ce|ve)(?:lo|la|li|le|ne)|gli|lo|la|li|le|mi|ti|si|ci|vi|ne)',w)
  while m:
    b,c=m[1],m[2]
    for x,bb in((b,b),(b+'e',b),(b[:-1],b[:-1]+'’'),(b[:-1]+'’',b)):
      if len(x)<2:continue
      if x in FORM and (FORM[x][1] in 'gmn' or FORM[x][1]=='p' and FORM[x][2] in(1,2,3,4)) and x not in LEX['scn']:
        if FORM[x][1]=='n' and x==b and not b.endswith('r') :continue
        if x==b[:-1] and len(b)>4:continue
        return FORM[x],c
      if x in PP and len(x)>4 and x==b:return ('PP',x,0),c
    m2=re.fullmatch('(.+?)(glielo|gliela|gli|lo|la|li|le|mi|ti|si|ci|vi|ne)',w)
    m=m2 if (m2 and m2[2]!=c) else None
  return None
CP={}
def clit(c,code):
  T=CLI[code]
  if c.startswith('glie'):
    return ('ci '+T[c[4:]] if code=='scn' else 'nce '+T[c[4:]]).split()
  if len(c)==4:return [T[c[0]+'i'],T[c[2:]]]
  return [T[c]]
ENC={'nap':{'’o':'lo','’a':'la','’e':'le','lle':'le'},'scn':{}}
PREP_=[('\\b([Aa])d? un tratto',lambda m:'Subito' if m[1]=='A' else 'subito'),('\\bGli è (?=per|che)','È '),('\\bgli è (?=per|che)','è '),('\\b(in|per|con|non) is(?=[bcdfgpqt])',r'\1 s'),('\\b([mtsv])el (?=[a-z])',r'\1e lo '),('\\bcel ','ce lo '),('non terra per','non terrà per'),('dei tuo prossimo','del tuo prossimo'),('\\b([Ss])é stess','\\1e stess'),('([Ss]uo|[Mm]io|[Tt]uo) unigenito',r'unigenito \1'),('di l[iì] a (poco|pochi)',r'dopo \1'),('([Qq])uand’anche',lambda m:('S' if m[1]=='Q' else 's')+'e pure'),("(?<=[a-z]) ed (egli|ella|esso)(?= [a-z]+?’)",r' ed \1')]
def FEM(w):return bool(re.search('(ità|zzion[ei]|sion[ei]|zion[ei]|gion[ei]|izz[ai]|ezza|a|gini|gine|ù)$',w)) and w not in('profeta',)
def tok(s):return re.findall(f'[{L}]+’?|[^{L}]+',s)
def conv(s,code):
  for a,b in PREP_:s=re.sub(a,b,s)
  s=re.sub('’(?=[“"])|(?<=[“"])’','’',s)
  T=tok(s);W=[];
  # W: list of [kind,word,orig]
  for x in T:
    if re.match(f'[{L}]',x):
      l=x.lower()
      if l.endswith('’') and l not in EL and l not in PRE and l not in ART and l not in('fa’','va’','da’','sta’','di’','dev’'):
        if l[:-1] in LEX['scn'] or l[:-1] in FORM or l[:-1] in an.F and l[:-1] not in('l',):
          W.append([x[:-1],l[:-1]]);W.append(['’' if 0 else '',None]);continue
        for e in 'oaei':
          if l[:-1]+e in an.F or l[:-1]+e in LEX['scn']:l=l[:-1]+e;break
      cap=x[0].isupper()
      if l in EL:l=EL[l]
      l=norm(l);W.append([x,l])
    else:W.append([x,None])
  idx=[i for i,w in enumerate(W) if w[1]]
  low=[W[i][1] for i in idx];sep=[]
  out=[]
  def gap(k):return ''.join(w[0] for w in W[idx[k]+1:(idx[k+1] if k+1<len(idx) else len(W))])
  head=''.join(w[0] for w in W[:idx[0]]) if idx else s
  skip=-1;res=[]
  def clause(k):
    j=k;r=[]
    while j>0 and not re.search('[.;:?!“”]',gap(j-1)):j-=1;r.append(low[j])
    return r
  isv=[False]*len(low)
  pr=lambda k:k and low[k-1] in FORM and FORM[low[k-1]][0] in('essere','avere')
  for k,w in enumerate(low):
    if w in FORM and w not in FORCE:
      pv=low[k-1] if k else ''
      cap=W[idx[k]][0][0].isupper()
      if w in NAME and cap:continue
      if w in('prese','messe','chiese','dette') and (pr(k) or pv in DET|{'cose','furono','sono','erano','parole'}):continue
      if w=='sei':continue
      if w=='presi' and pv in('li','lo','la','l’','io','mi','ti','vi','e','ne') and not pr(k):isv[k]=True;continue
      if w in NOUN and not(w in an.VOK and pv not in DET):
        if not(pv in('io','tu','egli','ella','noi','voi','essi','non','si','ti','mi','ci','vi','chi','lui','che','ne','gli') and w not in('stato','stata','stati','state','fatto','fatta','fatti','fatte','detto','dette','detta','morto','morti')) :continue
      if pv in('il','un','una','del','della','al','alla','dal','dalla','nel','nella','sul','sulla','suo','sua','mio','mia','tuo','tua','questo','quel','ogni') and FORM[w][1] in 'psmr' and FORM[w][0] not in('essere','avere'):continue
      isv[k]=True
  for k,w in enumerate(low):
    if k<=skip:continue
    o=W[idx[k]][0];nx=low[k+1] if k+1<len(low) else '';pv=low[k-1] if k else '';g=gap(k);tight=(g in(' ','') )
    cap=o[0].isupper();r=None
    if w in ART and not(w in CLW|{'lo'} and pv and 0):
      vb=k+1<len(low) and tight and (isv[k+1] or nx in CLW and nx not in ART or nx in('ha','ho')) 
      if w=='gli' and vb:r=CLI[code]['gli']
      elif w=='le' and vb and k+1<len(low) and isv[k+1] and FORM[nx][0] in DAT:r=CLI[code]['gli']
      else:r=A[code][ART[w]]
    elif w=='da’' and nx in('dunque','al','a','loro','gli','ai','alla','ad','retta','ordine','il','lo','la','anche','agli','un','pure','ora'):r='duna' if code=='scn' else 'dà'
    elif w in PRE:
      if w=='dei' and cap:r='dei'
      else:r=prep(*PRE[w],code)
    elif w=='uno' and nx and g==' ' and re.match('s[bcdfgmnpqrtv]|z|gn|ps',nx) and nx not in('sta','spirito_'):r='un' if code=='scn' else 'nu'
    elif w=='un' :r='un' if code=='scn' else 'nu'
    elif w in('una',):r='na' if not (g.strip() or not nx) else ('una')
    elif w in('di','da','con','per','in'):
      r=PR[code][w]
      if w=='in':r='’n'
      if w=='di' and code=='nap':r='\2e'
    elif w=='a' or w=='ad':r='a'
    elif w=='che':
      r='ca'
      if cap and k==0 or cap and re.search('[“?:!.]',gap(k-1) if k else '') or pv in('non sapere',):r='chi' if code=='scn' else 'che'
    elif w=='loro':
      if pv in PRE or pv in ART and nx:
        if code=='nap' and nx and tight and nx not in FORM:
          r=None;low[k],low[k+1]=nx,'\1lloro';W[idx[k]][0],W[idx[k+1]][0]=(W[idx[k+1]][0],'lloro');isv[k]=isv[k+1];isv[k+1]=False;w=low[k];o=W[idx[k]][0];cap=o[0].isupper()
        else:r='so'
      elif k and FORM.get(pv,('',))[0]=='essere' and nx and tight and nx not in FORM:r='lu so' if code=='scn' and nx[-1] in 'oe' else 'li so' if code=='scn' and nx[-1]=='i' else 'so' if code=='scn' else 'lloro'
      elif k and (isv[k-1] or pv in PP or pv in('detto','dato','fatto')):r='a iddi' if code=='scn' else 'a lloro'
      elif pv in('di','a','da','con','per','fra','tra','in','su','contro','sopra','verso','dietro','davanti','ad','a’','presso','attorno','dopo','addosso','come'):r='iddi' if code=='scn' else 'lloro'
      else:r='so' if code=='scn' else 'lloro'
    elif w in('mi','ti','si','ci','vi','ne'):
      r=CLI[code][w]
      if w in('ci','vi') and nx in FORM and FORM[nx][0]=='essere' and 'voi' not in clause(k):r='ci' if code=='scn' else 'nce'
    elif w in('me','te','se','ce','ve') and nx in('lo','la','li','le','ne','l’','n’') and tight and pv not in('a','di','da','con','per','in','su','contro','verso','davanti','fra','presso','dinanzi','sopra','come','dietro','ad','senza') and w!='se' or w=='se' and nx=='ne' or w=='se' and nx.startswith('stess'):r=('se' if nx.startswith('stess') else CLI[code][w[0]+'i']) if w!='ce' else CLI[code]['ci']
    elif w in('glielo','gliela','glieli','gliele','gliene'):r=' '.join(clit(w,code))
    elif w[0]=='\1':r=w[1:]
    elif w in('quegli','quei') and isv[k+1:k+2]==[True]:r='chiddu' if code=='scn' else 'chillo'
    elif w in('alcuno','alcuna','alcun') and 'non' in clause(k)|{0} if False else w in('alcuno','alcuna','alcun') and set(clause(k))&{'non','né','senza'}:r=('nudda' if code=='scn' else 'nisciuna') if w=='alcuna' else ('nuddu' if code=='scn' else 'nisciuno')
    elif w=='sei' and not(nx in PRE or nx in ART or 'tu' in low[max(0,k-4):k+4] or not nx or pv in('non','ti','dove','chi','ne','ci','se','mi') or nx in PP or nx=='stato' or pv=='che' and nx[-1:] not in 'ie'):r='sei' if code=='scn' else 'seje'
    elif w=='sei':r='si' if code=='scn' else 'si’'
    elif w in('tu','egli','ella','voi','essi','noi') and k and isv[k-1] and gap(k-1)==' ' and '?' in s and FORM[low[k-1]][1]!='r':
      res[-1]=(res[-1][0],'');r='';g=g or ' '
    if r is None and code=='nap' and re.fullmatch('mi[oa]|miei|mie|tu[oa]|tuoi|tue|su[oa]|suoi|sue|[nv]ostr[oaie]',w) and nx and tight and nx not in FORM|{}.keys() if False else False:pass
    if r is None and code=='nap' and w in POSS and nx and g==' ' and not isv[k+1] and nx not in ('e','o','a','di','che','in','per','ma','non') and not nx.startswith('\1') and nx not in PRE and nx not in ART:
      p=LEX['nap'][w];art=pv in ART or pv in PRE or pv in('un','una','questo','questa','questi','queste','quel','quella','quei')
      low[k],low[k+1]=nx,'\1'+p;W[idx[k]][0],W[idx[k+1]][0]=W[idx[k+1]][0],p
      isv[k]=isv[k+1];isv[k+1]=False;w=low[k];o=W[idx[k]][0];nx=low[k+1]
      if not art and w in KIN:res.append((('’o ' if p[-1]=='o' else '’a ' if p[-1]=='a' else '’e '),''));
      cap=o[0].isupper()
    if r is None and isv[k]:
      inf,t,n=FORM[w];cl=None
      if w in('sono','son'):
        n=0 if ('io' in clause(k) or 'mi' in clause(k)[:1]) else 5
        if n==5 and 'io' not in clause(k):
          for q in low[k+1:k+4]:
            if q in('nulla','niente'):n=0;break
            if q in('l’','il','colui','un','una','stato','venuto','la','con'):n=0;break
            if q[-1] in 'ie' and q not in ('di','che','e','le','i','gli'):break
            if q[-1]=='o' and q not in('molto','ciò','quando','secondo','no'):n=0;break
      if inf=='accorrere' and pv=='si':inf='accorgere'
      if t=='p' and n==1 and inf.endswith('are') and inf in an.allc and w not in('dai','fai','stai','vai'):
        cz=clause(k)
        if 'tu' not in cz and 'ti' not in cz[:2] and (set(cz)&{'egli','ella','chiunque','nessuno','ognuno','uno','eterno','iddio','dio','affinché','qualcuno','re'}):n=2
      if w=='abbi':t='m'
      if t=='p' and n==1 and inf.endswith('are') and w not in('dai','fai','stai','vai') and 'io' in clause(k) and 'tu' not in clause(k):n=0
      if t=='p' and n==1 and not inf.endswith('are') and w not in('hai','puoi','vuoi','sai','devi') and not set(clause(k))&{'tu','che','se','quando','come','perché','non','chi','dove','quello','ciò','poiché','quel','cui','quale','né','allorché','finché','mentre','affinché'} and '?' not in gap(k):t='m'
      if t=='s':
        if n==0:n=2 if 'io' not in clause(k) else 0
        cz=clause(k)
        if n in(2,5) and not(set(cz)&{'che','affinché','perché','se','chiunque','finché','benché','quando','chi','non','dove','qualunque','prima','quantunque','né','quale','quali','cui'}):t='s' if inf=='essere' else 'j'
      if t=='j' and n==0:n=2 if 'io' not in clause(k) else 0
      if t=='i' and w.endswith('a') and n==2:n=2
      r=verb(inf,t,n,code)
      if inf=='avere' and code=='scn' and r in('havi',) and (nx in PP or re.search('[ts][oaie]$',nx) and nx not in('tutto','tutti','tutte','tutta','molto','molti','questo','questa','stesso','quanto','tanto','tanti','spirito','diritto','vita','questi','queste','potestà') or low[k+2:k+3] and low[k+2] in PP and nx in('già','anche','tanto','mai','egli','sempre','pure','ella','fatto')):r='ha'
      if inf=='avere' and code=='nap' and w!='abbi' and not(nx in PP or re.search('[tsd][oaie]$',nx) or low[k+2:k+3] and (low[k+2] in PP or low[k+2] in('fatto','detto','dato','messo','preso'))) and nx not in('da','a'):
        q=verb('tenere',t,n,code);r=q or r
      if w=='esser' or w=='essere':r='essiri' if code=='scn' else 'essere'
    if r is None:
      if w in LEX[code]:r=LEX[code][w]
      elif w in PP and w not in NAME:r=part(*PP[w],code)
      elif not(w in NAME and cap) and w not in NOUN and encl(w):
        (inf,t,n),c=encl(w)
        cs=clit(c,code)
        if inf=='PP':
          b=LEX[code].get(t) or part(*PP[t],code);r=' '.join(cs)+' '+b if 0 else b
          r=(('doppu ca s’appi ' if 0 else '')+b)
        else:
          b=verb(inf,t,n,code) or ''
          if code=='scn':r=b+''.join(cs)
          else:
            if t=='n':b=re.sub('[àáéì]$',lambda m:{'à':'ar','é':'er','ì':'ir'}.get(m[0],''),b);b=re.sub('ere$','er',b)
            r=b.rstrip('’')+''.join(ENC['nap'].get(x,x) for x in cs)
        r=re.sub('^va’?(?=(te|tinn|mm|ti))','vat' if r[2:3]=='t' or r[3:4]=='t' else 'va',r)
        r=r.replace('dàce','dance').replace('dàme','damme').replace('dàte','datte').replace('dàne','danne').replace('dàlle','dalle').replace('dàlo','dallo').replace('fàme','famme').replace('fàce','facce') if code=='nap' else r
        if ' a' in r and inf=='dovere':r=' '.join(cs)+' '+verb(inf,t,n,code)
      elif w in NAME and cap:r=o.rstrip('’') if len(w)>1 else o
      elif w in FORM and w not in NOUN and FORM[w][1]=='n':r=verb(FORM[w][0],'n',0,code)
      else:r=phon(w,code)
      if r is None:r=phon(w,code)
    if w not in NAME and ('ii' in r or 'uu' in r) and r not in('sii','dii','pii','vii','ii'):r=r.replace('ii','i').replace('uu','u')
    if o.isupper() and len(o.rstrip('’'))>1:r=r.upper()
    elif cap:
      m=re.search(f'[{L}]',r)
      if m:r=r[:m.start()]+r[m.start()].upper()+r[m.start()+1:]
    if g=='' and o.endswith('’'):g=' '
    res.append((r,g))
  t=head+''.join(a+b for a,b in res)
  t=re.sub('’ (?=[“"])','’ ',t)
  Vv=f'(?=[{VOWEL}])';Bg=f'(?<![{L}’])'
  if code=='scn':
    t=re.sub(Bg+'([Ll])[uai] '+Vv,r'\1’',t);t=re.sub('l’ +',"l’",t);t=re.sub('L’ +',"L’",t)
    t=re.sub(Bg+'([Nn])a '+Vv,r'\1’',t);t=re.sub(Bg+'([Dd])i '+Vv,r'\1’',t);t=re.sub(Bg+'([CcMmTtSs])i (?=[eèEÈ]|a[vp]|h)',r'\1’',t)
    t=re.sub(f'([Ll])’(?=([bcdfgjklmnpqrstvwxyzBCDFGJKLMNPQRSTVWXYZ][{L}]*))',lambda m:m[1]+('a ' if FEM(m[2]) else 'u ')if m[1]=='l' or 1 else m[0],t)
    t=re.sub("’n (?=[pbm])","’m ",t);t=re.sub(Bg+"nta (?=l’)","nta ",t)
  else:
    t=re.sub("(?<![%s’])’[oae] %s"%(L,'(?=[aeiouàèéòúóÀEAOUI])'),"ll’",t);t=re.sub('d’’[oae] (?=[aeiouàèéòAEOUI])',"\2e ll’",t);t=re.sub("([Ll]l)’ +",r'\1’',t)
    t=re.sub(Bg+'([Nn])[ua] '+Vv,r'\1’',t);t=re.sub("\2e (?=[aeiouAEIOUàèéò])","d’",t);t=t.replace('\2','’');t=re.sub(Bg+'([CcMmTtSsVv]|[Nn]c)e (?=[aàeèo]|h)',r'\1’',t)
    t=re.sub(f'(’e )?[Ll]l’(?=([bcdfgjklmnpqrstvwxyzBCDFGJKLMNPQRSTVWXYZ][{L}]*))',lambda m:('d’' if m[1] else '')+('’a ' if FEM(m[2]) else '’o '),t)
    t=re.sub(Bg+"’[oa] (?=(?:ha|haje|hanno|aggio|avimmo|avite|av(?:ev|ív|év|ett|est|iste|ess|iss|arr)[a-zíéàè]+)(?![a-zàèéìòù]))","ll’",t)
    t=re.sub("(dint|ncopp)’a (’[oae]) ",r"\1’\2 ",t);t=re.sub("’n (?=[pbm])","’m ",t)
  t=re.sub('  +',' ',t);t=re.sub(' ([,.;:?!”])',r'\1',t)
  m=re.search(f'[{L}]',t)
  if m and s and re.search(f'[{L}]',s)[0].isupper():t=t[:m.start()]+t[m.start()].upper()+t[m.start()+1:]
  return t.strip()
POSS=set('mio mia miei mie tuo tua tuoi tue suo sua suoi sue nostro nostra nostri nostre vostro vostra vostri vostre'.split())
if __name__=='__main__':
  codes=[a for a in sys.argv[1:] if a in('scn','nap')] or ['scn','nap'];refs=[a for a in sys.argv[1:] if a not in('scn','nap')]
  if refs:
    for r in refs:
      b,cv=r.rsplit(' ',1);c,v=cv.split(':');a,z=(v.split('-')+[v])[:2]
      for j in range(int(a),int(z)+1):
        x=SRC[b][int(c)-1][j-1];print(b[:4],c,j,x) if '-q' not in sys.argv else 0
        for k in codes:print('  ',k,conv(x,k))
  else:
    for k in codes:
      o={b:[[conv(v,k) for v in c] for c in SRC[b]] for b in SRC}
      json.dump({'v':o,'gaps':[],'merged':[]},open(f'/root/w/out/{k}.json','w'),ensure_ascii=False)
      print(k,sum(len(c) for b in o.values() for c in b),sum(1 for b in o.values() for c in b for v in c if not v))
