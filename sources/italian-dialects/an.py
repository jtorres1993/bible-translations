"""Italian verb analyser: table form -> (infinitive, tense, person) built from the infinitives the Riveduta uses"""
import json,re,collections
F=json.load(open('/tmp/itf.json'))
LET="A-Za-zÀ-ÿ"
IRR={}
def T(inf,**k):
  for t,v in k.items():IRR.setdefault(inf,{})[t]=v.split()
# tenses: p present, i imperfect, r remote past, f future, c conditional, s subj. present, j subj. imperfect, g gerund, m imperative (2sg)
T('essere',p='sono sei è siamo siete sono',i='ero eri era eravamo eravate erano',r='fui fosti fu fummo foste furono',f='sarò sarai sarà saremo sarete saranno',c='sarei saresti sarebbe saremmo sareste sarebbero',s='sia sii sia siamo siate siano',j='fossi fossi fosse fossimo foste fossero',g='essendo')
T('avere',p='ho hai ha abbiamo avete hanno',i='avevo avevi aveva avevamo avevate avevano',r='ebbi avesti ebbe avemmo aveste ebbero',f='avrò avrai avrà avremo avrete avranno',c='avrei avresti avrebbe avremmo avreste avrebbero',s='abbia abbi abbia abbiamo abbiate abbiano',j='avessi avessi avesse avessimo aveste avessero',g='avendo')
T('fare',p='faccio fai fa facciamo fate fanno',i='facevo facevi faceva facevamo facevate facevano',r='feci facesti fece facemmo faceste fecero',f='farò farai farà faremo farete faranno',c='farei faresti farebbe faremmo fareste farebbero',s='faccia faccia faccia facciamo facciate facciano',j='facessi facessi facesse facessimo faceste facessero',g='facendo',m="fa'")
T('dire',p='dico dici dice diciamo dite dicono',i='dicevo dicevi diceva dicevamo dicevate dicevano',r='dissi dicesti disse dicemmo diceste dissero',f='dirò dirai dirà diremo direte diranno',c='direi diresti direbbe diremmo direste direbbero',s='dica dica dica diciamo diciate dicano',j='dicessi dicessi dicesse dicessimo diceste dicessero',g='dicendo',m="di'")
T('dare',p='do dai dà diamo date danno',i='davo davi dava davamo davate davano',r='diedi desti diede demmo deste diedero',f='darò darai darà daremo darete daranno',c='darei daresti darebbe daremmo dareste darebbero',s='dia dia dia diamo diate diano',j='dessi dessi desse dessimo deste dessero',g='dando')
T('stare',p='sto stai sta stiamo state stanno',i='stavo stavi stava stavamo stavate stavano',r='stetti stesti stette stemmo steste stettero',f='starò starai starà staremo starete staranno',s='stia stia stia stiamo stiate stiano',j='stessi stessi stesse stessimo steste stessero',g='stando')
T('andare',p='vado vai va andiamo andate vanno',f='andrò andrai andrà andremo andrete andranno',c='andrei andresti andrebbe andremmo andreste andrebbero',s='vada vada vada andiamo andiate vadano',m="va'")
T('venire',p='vengo vieni viene veniamo venite vengono',r='venni venisti venne venimmo veniste vennero',f='verrò verrai verrà verremo verrete verranno',c='verrei verresti verrebbe verremmo verreste verrebbero',s='venga venga venga veniamo veniate vengano')
T('potere',p='posso puoi può possiamo potete possono',f='potrò potrai potrà potremo potrete potranno',c='potrei potresti potrebbe potremmo potreste potrebbero',s='possa possa possa possiamo possiate possano')
T('volere',p='voglio vuoi vuole vogliamo volete vogliono',r='volli volesti volle volemmo voleste vollero',f='vorrò vorrai vorrà vorremo vorrete vorranno',c='vorrei vorresti vorrebbe vorremmo vorreste vorrebbero',s='voglia voglia voglia vogliamo vogliate vogliano')
T('dovere',p='devo devi deve dobbiamo dovete devono',f='dovrò dovrai dovrà dovremo dovrete dovranno',c='dovrei dovresti dovrebbe dovremmo dovreste dovrebbero',s='debba debba debba dobbiamo dobbiate debbano')
T('sapere',p='so sai sa sappiamo sapete sanno',r='seppi sapesti seppe sapemmo sapeste seppero',f='saprò saprai saprà sapremo saprete sapranno',s='sappia sappi sappia sappiamo sappiate sappiano')
T('vedere',r='vidi vedesti vide vedemmo vedeste videro',f='vedrò vedrai vedrà vedremo vedrete vedranno')
T('vivere',r='vissi vivesti visse vivemmo viveste vissero',f='vivrò vivrai vivrà vivremo vivrete vivranno')
T('tenere',p='tengo tieni tiene teniamo tenete tengono',r='tenni tenesti tenne tenemmo teneste tennero',f='terrò terrai terrà terremo terrete terranno',s='tenga tenga tenga teniamo teniate tengano')
T('morire',p='muoio muori muore moriamo morite muoiono',f='morrò morrai morrà morremo morrete morranno',s='muoia muoia muoia moriamo moriate muoiano')
T('rimanere',p='rimango rimani rimane rimaniamo rimanete rimangono',r='rimasi rimanesti rimase rimanemmo rimaneste rimasero',f='rimarrò rimarrai rimarrà rimarremo rimarrete rimarranno',s='rimanga rimanga rimanga rimaniamo rimaniate rimangano')
T('cadere',r='caddi cadesti cadde cademmo cadeste caddero',f='cadrò cadrai cadrà cadremo cadrete cadranno')
T('bere',p='bevo bevi beve beviamo bevete bevono',i='bevevo bevevi beveva bevevamo bevevate bevevano',r='bevvi bevesti bevve bevemmo beveste bevvero',f='berrò berrai berrà berremo berrete berranno',s='beva beva beva beviamo beviate bevano',g='bevendo')
T('porre',p='pongo poni pone poniamo ponete pongono',i='ponevo ponevi poneva ponevamo ponevate ponevano',r='posi ponesti pose ponemmo poneste posero',f='porrò porrai porrà porremo porrete porranno',s='ponga ponga ponga poniamo poniate pongano',g='ponendo')
T('trarre',p='traggo trai trae traiamo traete traggono',i='traevo traevi traeva traevamo traevate traevano',r='trassi traesti trasse traemmo traeste trassero',f='trarrò trarrai trarrà trarremo trarrete trarranno',g='traendo')
T('condurre',p='conduco conduci conduce conduciamo conducete conducono',i='conducevo conducevi conduceva conducevamo conducevate conducevano',r='condussi conducesti condusse conducemmo conduceste condussero',f='condurrò condurrai condurrà condurremo condurrete condurranno',g='conducendo')
T('uscire',p='esco esci esce usciamo uscite escono',s='esca esca esca usciamo usciate escano')
T('udire',p='odo odi ode udiamo udite odono',s='oda oda oda udiamo udiate odano')
T('salire',p='salgo sali sale saliamo salite salgono',s='salga salga salga saliamo saliate salgano')
T('sedere',p='siedo siedi siede sediamo sedete siedono',s='sieda sieda sieda sediamo sediate siedano')
T('scegliere',p='scelgo scegli sceglie scegliamo scegliete scelgono')
T('togliere',p='tolgo togli toglie togliamo togliete tolgono')
T('piacere',p='piaccio piaci piace piacciamo piacete piacciono',r='piacqui piacesti piacque piacemmo piaceste piacquero')
T('nascere',r='nacqui nascesti nacque nascemmo nasceste nacquero')
RP='''prendere:pres|mettere:mis|rispondere:rispos|scrivere:scriss|chiedere:chies|uccidere:uccis|rendere:res|scendere:sces|discendere:disces|ardere:ars|chiudere:chius|correre:cors|accorrere:accors|percorrere:percors|dividere:divis|giungere:giuns|raggiungere:raggiuns|aggiungere:aggiuns|sopraggiungere:sopraggiuns|leggere:less|eleggere:eless|perdere:pers|piangere:pians|nascondere:nascos|ridere:ris|rompere:rupp|scegliere:scels|sciogliere:sciols|cogliere:cols|raccogliere:raccols|accogliere:accols|togliere:tols|spargere:spars|stendere:stes|tendere:tes|vincere:vins|volgere:vols|rivolgere:rivols|sconvolgere:sconvols|spingere:spins|respingere:respins|conoscere:conobb|crescere:crebb|accrescere:accrebb|dirigere:diress|distruggere:distruss|struggere:struss|cingere:cins|dipingere:dipins|fingere:fins|percuotere:percoss|scuotere:scoss|muovere:moss|commuovere:commoss|tingere:tins|ungere:uns|cuocere:coss|accendere:acces|offendere:offes|difendere:difes|intendere:intes|permettere:permis|promettere:promis|commettere:commis|riprendere:ripres|apprendere:appres|comprendere:compres|sorprendere:sorpres|descrivere:descriss|prescrivere:prescriss|trafiggere:trafiss|affliggere:affliss|sconfiggere:sconfiss|friggere:friss|reggere:ress|proteggere:protess|risolvere:risolv|decidere:decis|recidere:recis|invadere:invas|radere:ras|immergere:immers|emergere:emers|concludere:conclus|conchiudere:conchius|rinchiudere:rinchius|sorgere:sors|risorgere:risors|insorgere:insors|porgere:pors|scorgere:scors|accorgere:accors|costringere:costrins|stringere:strins|estinguere:estins|spegnere:spens|concedere:concess|succedere:success|discutere:discuss|sospendere:sospes|appendere:appes|spendere:spes|svolgere:svols|avvolgere:avvols|travolgere:travols|apparire:apparv|parere:parv|soccorrere:soccors|trascorrere:trascors|rimettere:rimis|sottomettere:sottomis|smettere:smis|deludere:delus|infrangere:infrans|frangere:frans|attendere:attes|scoprire:scopers|coprire:copers|aprire:apers|offrire:offers|cospargere:cospars|congiungere:congiuns|pungere:puns|mungere:muns|compiangere:compians|astergere:asters|tergere:ters|ergere:ers|assalire:assals|dolere:dols|valere:vals|prevalere:prevals|tacere:tacqu|giacere:giacqu|mescere:mesc|rivedere:rivid|prevedere:previd|provvedere:provvid|avvedere:avvid|ravvedere:ravvid'''
for x in RP.split('|'):
  inf,r=x.split(':');st=inf[:-3];v=inf[-3]
  IRR.setdefault(inf,{}).setdefault('r',[r+'i',st+{'e':'esti','i':'isti'}[v],r+'e',st+{'e':'emmo','i':'immo'}[v],st+{'e':'este','i':'iste'}[v],r+'ero'])
for pre,base in [(a,b) for b,ps in {'fare':'dis sodis','dire':'bene male contrad pre ri','venire':'av di per in ri con inter prov sov pre s','tenere':'con man ot sos rat ap trat rit','porre':'im com op pro dis es de sup sotto s ri','trarre':'con at ri sot at dis','condurre':'','stare':'sopra','uscire':'ri','salire':'as ri','cadere':'ac ri s de','vedere':'ri pre','vivere':'soprav ri','dare':'','cogliere':'','sedere':'pos','rimanere':'','volere':'','dovere':'','morire':'','udire':'','avere':'ri'}.items() for a in ps.split()]:
  IRR[pre+base]={t:[pre+x for x in v] for t,v in IRR[base].items()}
for pre,b in(('ri','condurre'),('pro','durre'),('ad','durre'),('in','durre'),('se','durre'),('ri','durre')):
  src={t:v for t,v in IRR['condurre'].items()}
  IRR[pre+b]={t:[pre+(x if b=='condurre' else x[3:]) for x in v] for t,v in src.items()}
ISC=set('finire capire patire punire ubbidire disubbidire unire stabilire costruire distribuire proibire fiorire guarire perire seppellire inorridire tradire scolpire colpire ferire favorire arricchire ambire apparire smarrire fallire gioire rapire riverire restituire istruire abolire ardire arrossire avvilire bandire compire contribuire custodire definire demolire digerire eseguire esaurire fornire garantire gradire impallidire impazzire imputridire indebolire ingrandire intenerire inaridire isterilire marcire munire nutrire obbedire partorire profferire preferire pulire reagire riunire ruggire sbalordire sbigottire schernire sparire spartire stupire svanire tossire trasferire usufruire vagire attribuire diminuire sostituire riferire conferire proferire appassire ringiovanire muggire incenerire intimidire atterrire concepire impedire abbellire scomparire ammonire erudire inferocire insuperbire assalire lambire ordire usurpire condire blandire'.split())-{'assalire','usurpire'}
infs=set(IRR)
for w,n in F.items():
  if re.fullmatch('[a-zà-ÿ]{2,}(are|ere|ire)',w):infs.add(w)
  m=re.fullmatch('([a-zà-ÿ]{2,}[aei]r)(si|gli|lo|la|li|le|mi|ti|ci|vi|ne)?',w)
  if m and len(w)>4:infs.add(m[1]+'e')
for w,n in F.items():
  if w in('però','perciò','ciò','può','falò','tranello','comò') or w in('udrò','torrò','percoterò'):continue
  m=re.fullmatch('(.{3,})(ò|arono|avano|ava|ando|avo|asse)',w)
  if m and not re.search('(r[ei]?|udr|orr|er|ir|dr|tr|vr)$',m[1]+'' if m[2]=='ò' and not re.search('(ir|er|tr|dr|vr|rr)ò$',w)==None else 'x'):infs.add(m[1]+('are'))
infs-=set('padre mare altare ire lire ecc genere cenere venere volere_ opere polvere altere sincere ere vere sere intere nere leggere_ carcere lettere pere schiere bandiere barriere miniere preghiere camere straniere tessere tenere_ povere uccellare nare pare are care chiare rare avare tare bare gare amare_ altare limitare pilastro singolare popolare militare lunare solare regolare lapidare_ focolare cellare collare solitare secolare familiare esemplare triangolare volgare vere pire dire_ vampire fere vipere ghiere costiere frontiere guerriere viere libere tenere_ zimare fiere misere sfere maniere lumiere macere'.split())
def conj(inf):
  st=inf[:-3];v=inf[-3];o={}
  if inf.endswith('rre'):return {}
  if v=='a':
    h=st+'h' if st[-1:] in 'cg' else st
    e=st[:-1] if st[-2:] in('ci','gi') or st[-3:]=='sci' else h
    i=st[:-1] if st[-1:]=='i' else h
    o['p']=[st+'o',i+'i',st+'a',i+'iamo',st+'ate',st+'ano'];o['i']=[st+x for x in 'avo avi ava avamo avate avano'.split()]
    o['r']=[st+x for x in 'ai asti ò ammo aste arono'.split()];o['f']=[e+x for x in 'erò erai erà eremo erete eranno'.split()];o['c']=[e+x for x in 'erei eresti erebbe eremmo ereste erebbero'.split()]
    o['s']=[i+x for x in 'i i i iamo iate ino'.split()];o['j']=[st+x for x in 'assi assi asse assimo aste assero'.split()];o['g']=[st+'ando'];o['m']=[st+'a'];o['pp']=[st+'ato']
  else:
    isc='isc' if inf in ISC else ''
    a=st+isc
    o['p']=[a+'o',a+'i',a+'e',st+('iamo' if st[-1:]!='i' else 'amo'),st+v+'te',a+'ono'];o['i']=[st+v+x for x in 'vo vi va vamo vate vano'.split()]
    if v=='e':o['r']=[st+x for x in 'ei esti é emmo este erono'.split()]
    else:o['r']=[st+x for x in 'ii isti ì immo iste irono'.split()]
    o['f']=[st+v+x for x in 'rò rai rà remo rete ranno'.split()];o['c']=[st+v+x for x in 'rei resti rebbe remmo reste rebbero'.split()]
    o['s']=[a+'a']*3+[st+'iamo',st+'iate',a+'ano'];o['j']=[st+v+x for x in 'ssi ssi sse ssimo ste ssero'.split()];o['g']=[st+'endo'];o['m']=[a+'i'];o['pp']=[st+('uto' if v=='e' else 'ito')]
  return o
FORM={};ALT=collections.defaultdict(set)
PRI={'p':1,'s':6,'i':0,'r':0,'f':0,'c':0,'j':2,'g':0,'m':3}
def score(i):return -(F.get(i,0)+F.get(i[:-1],0))
allc={}
for inf in sorted(infs,key=lambda i:(i not in IRR,score(i))):
  c=conj(inf);c.update({t:v for t,v in IRR.get(inf,{}).items()});allc[inf]=c
  for t,v in c.items():
    if t in('pp',):continue
    for n,x in enumerate(v):
      if x not in F:continue
      k=(PRI[t],)
      old=FORM.get(x)
      if old is None or (PRI[t]<PRI[old[1]] and inf==old[0]):FORM[x]=(inf,t,n if t!='m' else 1)
# extra spellings
X={'avea':('avere','i',2),'aveano':('avere','i',5),'avean':('avere','i',5),'han':('avere','p',5),'dan':('dare','p',5),'son':('essere','p',5),'sian':('essere','s',5),'siam':('essere','p',3),'eran':('essere','i',5),'furon':('essere','r',5),'saran':('essere','f',5),'fo':('fare','p',0),'fan':('fare','p',5),'vo':('andare','p',0),'van':('andare','p',5),'stan':('stare','p',5),'dette':('dare','r',2),'dettero':('dare','r',5),'diè':('dare','r',2),'dànno':('dare','p',5),'debbo':('dovere','p',0),'debbono':('dovere','p',5),'dee':('dovere','p',2),'dev’':('dovere','p',2),'può':('potere','p',2),'puote':('potere','p',2),'possa':('potere','s',2),'vuol':('volere','p',2),'vien':('venire','p',2),'dovea':('dovere','i',2),'potea':('potere','i',2),'facea':('fare','i',2),'veggo':('vedere','p',0),'vegga':('vedere','s',2),'veggono':('vedere','p',5),'seggo':('sedere','p',0),'segga':('sedere','s',2),'fe’':('fare','r',2),'fa’':('fare','m',1),'va’':('andare','m',1),'di’':None,'dà':('dare','p',2),'sii':('essere','m',1),'morì':('morire','r',2),'giacque':('giacere','r',2),'tacque':('tacere','r',2)}
for k,v in X.items():
  if v:FORM[k]=v
for a0,b0,fr in(('udr','udire','f'),('torr','togliere','f'),('mover','muovere','f'),('percoter','percuotere','f'),('commover','commuovere','f'),('apparterr','appartenere','f'),('scoter','scuotere','f')):
  for n0,e0 in enumerate('ò ai à emo ete anno'.split()):
    if a0+e0 in F:FORM[a0+e0]=(b0,fr,n0)
for a0,b0,n0 in(('giacciono','giacere',5),('appartengono','appartenere',5),('raccolgono','raccogliere',5),('seggono','sedere',5),('tolgono','togliere',5),('salgono','salire',5),('sciolgono','sciogliere',5)):FORM[a0]=(b0,'p',n0)
for x in F:
  for a0,b0 in(('mov','muovere'),('percot','percuotere'),('scot','scuotere'),('commov','commuovere')):
    if x.startswith(a0) and x not in FORM:
      for t0,L0 in(('i','evo evi eva evamo evate evano'),('g','endo'),('p','x x x iamo ete x')):
        for n0,e0 in enumerate(L0.split()):
          if x==a0+e0:FORM[x]=(b0,t0,n0)
for x in list(F):
  m=re.fullmatch('(.*[aei]v)(a|ano)',x)
  # -ea / -eano imperfects
  if x.endswith('ea') and x[:-1]+'va' in FORM or x.endswith('eano') and x[:-3]+'vano' in FORM:
    FORM.setdefault(x,FORM.get(x[:-1]+'va') or FORM.get(x[:-3]+'vano'))
  if re.search('(an|on|en|in|am|em|im)$',x) and x+'o' in FORM and x not in FORM:FORM[x]=FORM[x+'o']
  if x.endswith('ar') or x.endswith('er') or x.endswith('ir'):
    if x+'e' in infs:FORM.setdefault(x,(x+'e','n',0))
  if x in infs:FORM.setdefault(x,(x,'n',0)) if x not in('essere','potere','volere','dovere','piacere','avere') else FORM.__setitem__(x,(x,'n',0))
CL=['gliela','glielo','glieli','gliele','gliene','melo','mela','meli','mele','mene','telo','tela','teli','tele','tene','celo','cela','velo','vela','veli','vele','vene','selo','sela','seli','sele','sene','gli','lo','la','li','le','mi','ti','si','ci','vi','ne']
for x in F:
  m=re.fullmatch('(.{3,}?)(erò|erai|erà|eremo|erete|eranno)',x)
  if m and x not in FORM and x not in('operai',):
    st=m[1];st=st[:-1] if st[-2:] in('ch','gh') else st
    i=st+'are';FORM[x]=(i,'f','erò erai erà eremo erete eranno'.split().index(m[2]));allc.setdefault(i,conj(i))
NOUN=set('''figliuoli figlio parola parole casa case via vie cose cosa parte parti opera opere porta porte tenda tende guerra forza messi messa spose sposa sposi campo campi vista piaga pena stima canto canti scala stato stati stata state regno regni suono dono doni pesi peso prova corso corsa conti conto danni danno segno segni sogno sogni grido grida lotta tempo monti monte monta onore fine pianto pianti visita visite resto resta festa feste gioia servi servo serve lode lodi piede guida timore fiore ordine ordini ordina voglia pane pani mano invidia sale abito abiti abita ombra porte legge leggi leggo volta volte lati lato riposo amore ama consiglio perdono comando lavoro lavori lavora viaggio soggiorno aiuto governo confine confini vele vela fumo fumi bacio luce luci odio odia odi offerta offerte offre offri fuoco pali cura cure tratto fondo conforto conforta principi principio fame cenere pasto pasti pasta rete reti pietra nome nomi nota noti note vino vini viti vite vita sete visto dato dati data date presa preso prese presi sorte sorta tesoro mostra genere genera modo modi colpo colpi colpa colpe forma forme regola carico carica compagno compagna canna pesca ospite ospiti accordo arco archi muro mura marcia marchio governa grazia grazie ringrazio scelta caccia misura misure forte forti santi santa salvo salva vivo viva vive vivi stretto stretta sette morto morta morti morte lungo lunga larga largo libero libera liberi allora ora ore ori orò vero vera schiava priva uva riva cattiva viva oliva comando sola solo soli sole sacco piano piana pieno piena secco secca nudo pari basta basti alto alta entro contro contra sopra avanti innanzi verso versa oltre sotto dietro tanto tutto tutti tutta tutte mezzo altro altri altra credenza terra terre terrò gente genti fronte fonte sangue bene male sia nuova nuovo volto conta santo prima posta posto poste posti fossa fosse fossi detto detta fatto fatti fatta fatte fata capo capi capa rovina rovine lancia lance ira ire faccia facce giudici giudice fila ferma fermo ferita ferite giro gira purifica pratica pratiche pianta piante fiamma causa cause trono abbraccio soffio ginocchia odore lamento mandato gridi dubbio dubita desiderio desidera onora popolo popola tribola turba turbe vento venti sacra sacri sacro soccorso spera spero speri spada'''.split())
VOK=set('lavora riposa canta suona prese dette messe chiese ama abita serve regna viva vive grida odia odi sale leggi resta mostra genera conforta spera spero basta confida giudica conta gira porta lodi trema lascia'.split())
if __name__=='__main__':
  D=collections.Counter()
  for x,(a,t,n) in FORM.items():D[t]+=F.get(x,0)
  print(len(infs),len(FORM),D)
  U=[(w,n) for w,n in F.items() if w not in FORM and w not in NOUN and n>2 and re.search('(ò|erà|ranno|rono|vano|va|ando|endo|ono|ete|iamo|asse|esse|ssero|rebbe|irà|arà|orrà)$',w)]
  print(' '.join(f'{w}:{n}' for w,n in sorted(U,key=lambda x:-x[1])[:260]))
  print('COLL',' '.join(f'{w}>{FORM[w][0]}.{FORM[w][1]}{FORM[w][2]}' for w,n in sorted(F.items(),key=lambda x:-x[1]) if w in FORM and n>25 and FORM[w][1] in 'psmjr'))
