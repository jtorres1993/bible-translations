import json,re,sys,collections
H='/root/w/dial/'
FRESH={'John','Matthew','Mark','Luke','Genesis','Exodus'}
AR='[\u0621-\u0652\u0670\u0671]'
W=re.compile('[§]?[¬]?[\u0621-\u0652\u0670\u0671]+[¥]?|§|¤')
marked=json.load(open(H+'marked.json'))['v']
fresh=json.load(open('/root/w/out/apd.json'))['v']
# --- fresh text -> marked form
S=collections.Counter()
for k in FRESH:
  for c in fresh[k]:
    for v in c:S.update(re.findall(AR+'+',v))
g=lambda w:S.get(w,0)
NB=set('بيت بيهو بني بين بيتو بيها بيلاطس بير بنفسجي بنات بيوت بيني بيتك بيهم بينا بتو بينك بيتي بنيامين بيناتهم بنى بيك بيوتكم بينكم بتي بتوئيل بيناتكم بيضا بيتها بتاع بيوتك بيكم بيع بناتي بناتو بتك بيوتهم بناتنا بتاعين بينو بيهن بيدر بناتهم بناتكم بينها بينهم بتاعة بيناتها بيناتنا بيوتنا بيض بيضة بيتكم بيبان بينهما بتولا بيتين بنين بيضو بنيان بيعة بيها'.split())
ONE=set('بدي بقول بعمل بطلع برسل بقدر بمشي بعرف بستاهل بكون بعرفو بطلب بحكم بجي بموت بعملها بديكم بخلي بكتر بقوّمو بعملو بضرب بشوف بجيب بباركك بلعن بقولو بفتكر بفتش بشهد بشرب بسمع بديهو بخليكم بخليك بحب بوريكم بهدم بلم بقيف بقوم بقبل بفكو بفتقد بفتح بعمّدكم بعلّم بعرفك بطلعو بطردهم بشيل بسقي بسبقكم برسلو بدفع بخاف بثبت ببني بآمن بوفي بوسع بوري بهلكهم بهلك بميز بمد بمجدو بمجد بلقى بلف بكمل بكلمهم بكلمكم بكلمك بكلم بكرم بكتب بقسم بقتلكم بقتل بفوت بعمّد بعلمكم بعفو بعظم بعرفهم بعرفها بعترف بعاين بضبح بصلي بشيلو بشوفو بشفيهو بشفي بشتكيكم بشتغل بشبهو بسلمو بسلم بسكن برمي برسلك برد بديها بديك بدفن بخليهو بحلف بحفظك بحفظ بحصد بحترم بحبو بجيك ببرر ببارك باكل باخد برجع'.split())
NR=set('سماوات سبت موت نهر وقت عبد حاجات تابوت حلم أكل معجزات ستارات حكم اتنين نجس حلقات كسر غني حلف استعداد فضل فجر نزل عترات عبرانيات صوت شبع سمحات دايات توب فهم فرح فرات فتح فتات عربات عجفانات عبراني طشت طشوت صلوات شوف شرب شجيرات سبوت زانيات رمانات رسل حكيمات حزن بقرات بعد ولع وثني نوم وقف وقع يوناني مليانات مضفورات مصريات مركبات محرقات مباني لاتيني كوريكات كهنوت كبر قيرواني قوم قوات قدم قطع قرى قرب عمل ضعيفات سمينات شينات حيوانات محلات نبات مبيت ميت موجودات علامات ظهر حبلانات لمبات تالت تاني تحت اتناشر قتلى قتل كلم فاضيات غنى عني عاقرات صدق شيل شهوات سياجات سيني سلم سرياني زيت زفت زاني خيرات خدامات حوت حواشات حمولات جنايني جاهلات جاهزات جاني جات تيماني تعب تبرعات باقيات أغاني إطارات اشتراك دفن حفظ سجن أمر أصل ولد شعب سكن ضرب خلق كتب طلب حب حق دم دين درب قلب خبز زرع لبس نور خوف نص سيف كيس خشب جلد عهد بخت سبع غضب صبر ملك نهب بيع سما هوا مسا شتا غدا عشا عيش جيش'.split())-{'جات','كلم','تحت','قتل'}
FNR=set('ما في فيها فيهو فيهم هو هي هم أنا إنت إنتو نحنا عندو عندها عندهم عندك عندي معاهو معاها معاهم معاك معاي ليهو ليها ليهم عليهو عليها عليهم كان كانت كانوا قال قالو قدام قدامو ورا تحت فوق جوه جنب بين حول حولها حولو زي من جا جات جو طلع نزل دخل شاف مات سمع عمل فضل بقى حصل خلى داير دايرين اسمو اسمها ماشي قاعد أكل أداك أدى خت أخد حلف عاش خاف سكن'.split())-{'أكل'}
PL2=set('كنتو إنتو سمعتو عرفتو شلتو جيتو جبتو آمنتو قلتو غفرتو خليتو ختيتو أكلتو أخدتو فديتو طلبتو زرعتو رسلتو دخلتو حبيتو تبتو أديتو بقيتو لقيتو كلمتو كتبتو قبلتو فهمتو صدقتو شكيتو سلمتو رفضتو رحلتو رجعتو حفظتو جهزتو تعبتو افتكرتو أسأتو اخترتو صليتو عملتو شفتو شافتو'.split())-{'شافتو','اخترتو','رسلتو','قلتو','كلمتو','كتبتو'}
KEEPW=set('وهو فهو ولو فلو وأو وأبو وأخو هو لو أو شنو منو أبو أخو ذو جو عدو عضو عيسو نبو دلو حلو علو نحو الجو برضو كأنو العدو يدعو أرجو أدعو تدعو العضو نبوخذراصو بوعزو أريو يهو مردخايو بدو سرو فرعو جثو نثو نمو سمو عبدنغو بيعفو يعفو بعفو ياهو بناياهو يشكو صفو فيشنو كفو نخو أشنو ألستو تشتو كهذو شو حمو يرجو ينجو بينجو بينمو كورنثو أفنيو كاربو طرو تاديو راعو مليتو أونو عدو'.split())
def nfresh(v):
  pl=bool(re.search('(كم|إنتو|كنتو|توا|تو)(?!'+AR+')',v))
  def f(m):
    w=m[0];p=''
    if w in('ليه','وليه'):return w[:-2]+'\u0650يه'
    if re.match('^و?ب(.+?)(كم|هم|ها|هو|ك|نا)$',w):
      q=re.match('^(و?)ب(.+?)(كم|هم|ها|هو|ك)$',w)
      if q and 'ب'+q[2] in ONE and w not in NB and not w.endswith('و'):return q[1]+'¬أ'+q[2]+q[3]
    if w in('ولي','ولكن','وليكم'):pass
    m2=re.match('^([وف])(?=.{2,})',w)
    core=w
    if m2:
      r=w[1:]
      if re.match('ب[يتن]',r) and r not in NB or r in ONE or r.startswith('ال') or g(r)>=g(w) or r in PL2:p=w[0];core=r
    # relative
    rel=''
    if core.startswith('ال') and len(core)>3:
      r=core[2:];b=r
      q=re.sub('ى$','',r)
      isb=(re.match('ب[يتن].',r) and r not in NB|{'بيضا','بيت','بير','بني','بيبان','بيتين'}) or r in ONE-{'برد','بلد'}
      if isb or r in FNR or (r not in NR and not r.endswith(('ين','ات')) and (g(r+'وا') or g(q+'وا') or re.search('(وا|تو|وهو|هو|يت|[^ا]ها)$',r) or re.match('ات[^ن]|است',r) or r.endswith('ني') and g(r[:-2]) or re.search('(تني|يتك|يتكم|تها|تيه|تيها|توه)$',r)) ) or r in('طلعت','عملت','حصلت','رجعت','حلفت','فضلت','قلت','كنت','كلمت','اتكلمت','وقعت','بقت','وقفت','مشيت','نجت','شهدت','دهنت','رفعت','قعدت','آمنت','رسلني','ضربت','ولدت','رعاني','شفاني'):
        rel='§';core=r
    x=core
    if re.match('ب[يتن].',x) and x not in NB and len(x)>3:x='¬'+x[1:]
    elif x in ONE:x='¬أ'+x[1:]
    if x.endswith('و') and x not in KEEPW and len(x)>2:
      if x.endswith('هو'):
        x=x[:-1]
      elif x in('ياتو','لأنو','إنو'):pass
      elif x in PL2 or (x.endswith('تو') and not x.endswith('اتو') and pl and rel==''  and x not in('بيتو','مرتو','رقبتو','صوتو','قريتو','خيمتو','مدينتو','موتو','مملكتو','وقتو','حياتو','بتو','ذاتو','قوتو','وصيتو','مشيئتو','عادتو','صورتو','شهادتو','بناتو','أختو','نهايتو','قدرتو','تحتو','جثتو','خدمتو','بركتو','تجارتو','آخرتو','رحمتو') and g(x[:-1])):x=x[:-1]+'¥'
      else:x=x[:-1]+'ه'
    return p+rel+x
  v=re.sub(AR+'+',f,v)
  # "li" preposition or "to me"
  v=re.sub('(?<!'+AR+')(و?)لي (?=(?!(?:إنو|عشان|لأنو|زي|في|من|لو|ما|يا|هل|أنا|كان|لمن|عليه|مع|معاك|دي|تاني|برضو|بس|شوية|فرصة|و..+|ف...+|ب..+|وين|كيف|دا|دي|اليوم|هنا|الليلة|شنو|منو|قدام|حاجة|حسب|لحدي)(?!'+AR+'))(?=('+AR+'+)))',lambda m:m[0] if 'ي'+m[2][1:] in IMPF and m[2] not in('يسوع','يوسف','يعقوب','يوحنا','يهوذا') else m[1]+'¤ ',v)
  return v
# --- paradigms
def para(perf,impf):
  o={}
  if perf.endswith('ى') or perf=='بدا':
    b=perf[:-1];o.update({'P3':perf,'P3f':b+'ت','PP':b+'وا','P1':b+'يت','P1n':b+'ينا','P2p':b+'يت¥','P2f':b+'يتي','P3o':b+'ا'})
    if perf=='أدى':o['P3f']='أدت'
  elif len(perf)==3 and perf[1]=='ا':
    s=perf[0]+perf[2]
    o.update({'P3':perf,'P3f':perf+'ت','PP':perf+'وا','P1':s+'ت','P1n':s+'نا','P2p':s+'ت¥','P2f':s+'تي'})
  elif len(perf)==2 or perf in('أحب','حب','اتلم','اتهز','ارتد'):
    o.update({'P3':perf,'P3f':perf+'ت','PP':perf+'وا','P1':perf+'يت','P1n':perf+'ينا','P2p':perf+'يت¥','P2f':perf+'يتي'})
  elif re.match('.*ا[^ا]$',perf) and perf[0] in 'أا' and len(perf)>=4:
    s=perf[:-2]+perf[-1];o.update({'P3':perf,'P3f':perf+'ت','PP':perf+'وا','P1':s+'ت','P1n':s+'نا','P2p':s+'ت¥','P2f':s+'تي'})
  else:o.update({'P3':perf,'P3f':perf+'ت','PP':perf+'وا','P1':perf+'ت','P1n':perf+'نا','P2p':perf+'ت¥','P2f':perf+'تي'})
  if o['P1'].endswith('تت'):pass
  d=impf[-1] in 'يىئا' and len(impf)>1 and impf not in('جي',)
  b=impf[:-1] if d else impf
  for p in 'يتنأ':o['I'+p]=p+impf;
  for p in 'يت':o['IP'+p]=p+b+'وا'
  o['ITf']='ت'+b+'ي'
  hollow=len(impf)>=3 and impf[-2] in 'وي' or len(impf)==2
  a='' if hollow or impf[0] in 'ا' and 0 else 'ا'
  if perf[0]=='ا' or (len(perf)==3 and not hollow) or perf in('مشى','رمى','جرى','حكى','لقى','بقى') :a='ا'
  elif impf=='دي':a='أ'
  else:a=''
  if perf in('حط','خت','شل','دل','شد','عد','رد','حب','شق','ظن'):a=''
  if perf=='ورى' or len(perf)==4 and perf[0] not in 'ا' or perf in('كلم','خبر','رسل','خلى','جهز','كمل','عاين','فتش','دور','نجى','نادى','قابل','عيط','ولى'):a=''
  o['M']=a+impf;o['MP']=a+b+'وا'
  return o
OBJ=['ه','ها','هم','ني','ك','كم','نا']
def expand(cp,ip,ct,it):
  A=para(cp,ip);B=para(ct,it);o={}
  if cp=='مرق' :pass
  for k in A:
    if k=='P3o':continue
    if A[k] not in o:o[A[k]]=B[k]
    for s in OBJ:
      x=A[k];y=B[k]
      if k=='P3':x=A.get('P3o',x);y=B.get('P3o',y)
      x=x[:-1] if x.endswith('وا') else x;y=y[:-1] if y.endswith('وا') else y
      x=x.replace('¥','و');y=y.replace('¥','و')
      if x and x[-1]=='ى':x=x[:-1]+'ا'
      if y and y[-1]=='ى':y=y[:-1]+'ا'
      if len(x+s)>3 and x+s not in o:o[x+s]=y+s
  return o
CV={}
for l in open(H+'cverbs.txt'):
  for x in l.strip().split('|'):
    a,b=x.split(' ');e=expand(*a.split('/'),*b.split('/'))
    for k,v in e.items():CV.setdefault(k,v)
BADV=set('جد جدا علم علمه علمك علمي حمل جعلت وضع عاد عام جلس سار نظر صير عود عودة حمله طرح مسك مسكه قبض قبضة خطئ لقي رى بصر رسل رسله رسلك رسلهم دعو كلم خبر خبرا نظرت سير ترك دركه عدد وجدان ظهر ظهره ظهرك ظهرهم ظهري كمل فعله فعلك فعلهم حبك حبه حبهم حبي حبها قسم قسمه حمها فعل مضي صنع صنعه تقدم غضبه غضبك غضبي غضبهم غضب حرق سؤال أحبك وضعه أجد تجد أعلم أعلن أدخل أصعد ظهرت ظهروا يظهر تظهر أظهر علمني علمنا علمهم علمت علموا أرجع سألني تبحث أخذ نبصر اخذ نجيب أجيب يجيب تجيب انظر أنظر'.split())-{'نظر','نظرت','وضع','جعلت','أنظر','انظر','نبصر','طرح','أصعد','أرجع','أخذ','اخذ','تجد','أجد','ترك','جلس','سار','عاد','أعلم','صنع','مضي','كلم'}
for w in BADV:CV.pop(w,None)
CL={}
for l in open(H+'classic.txt'):
  for x in l.strip().split('|'):
    if ' ' in x:a,b=x.split(' ',1);CL[a]=b
SUFX=['هم','ها','كم','نا','ه','ك','ي']
PRE=['وبال','وال','فال','بال','كال','ولل','لل','ال','وب','ول','و','ف','ب','ل','ك','']
def nominal(w,T,minl=3,guard=()):
  # w: word without marks. returns converted or None
  for pr in PRE:
    if not w.startswith(pr) or len(w)-len(pr)<2:continue
    x=w[len(pr):]
    if pr in('ب','ل','ك','وب','ول') and x in FUNC:continue
    if pr and x in T and (len(x)>=3) and (pr in('و','ف','ال','وال','لل','بال','فال','ولل','وبال','كال') or len(x)>3) and w not in guard:
      y=T[x]
      if pr.endswith(('ال','لل')) and ' ' in y:y=y.replace(' ',' ال',1) if 0 else y
      return pr+y
  for pr in PRE:
    if not w.startswith(pr) or pr.endswith(('ال','لل')):continue
    x=w[len(pr):]
    for s in SUFX:
      if x.endswith(s) and len(x)-len(s)>=minl-(0 if pr else 1)*0:
        b=x[:-len(s)]
        for c in((b[:-1]+'ة') if b.endswith('ت') else b,):
          if c in T and c in NOMS and w not in guard:
            y=T[c]
            if ' ' in y:return None
            if y.endswith('ة'):y=y[:-1]+'ت'
            if y.endswith('ى'):y=y[:-1]+'ا'
            return pr+y+s
  return None
NOMS=set(CL)-{'معا','ألعل','لعل'}
IDX={'acq':5,'acw':6,'ayh':7,'acx':8,'abv':9,'ars':10}
BASE={'acq':4,'acw':3,'ayh':4,'acx':4,'abv':4,'ars':4}
import sys as _s;_s.path.insert(0,'/root/w/dial2')
from over import OV,VO,CFG
TB={k:{} for k in IDX}
for l in open(H+'table.txt'):
  if l[0]=='#' or '|' not in l:continue
  p=[x.strip() for x in l.rstrip('\n').split('|')]
  for k in IDX:
    i=BASE[k];TB[k].setdefault(p[0],OV[k].get(p[0],p[0] if p[i]=='=' else p[i]))
FUNC=set('دا دي ديل داك ديك ديلاك منو شنو ليه وين كيف متين كم ياتو ياتا زي كدا برضو لمن عشان لو لكن بس إنو لأنو هسع هنا هناك لحدي بعدين نحنا إنتو إنت إنتي هم هو سوا حق لسه أيوا شديد يلا تعال داير دايرة دايرين'.split())
NOMS|={p for k in TB for p in TB[k] if p not in FUNC and p not in('سما','مسا','شتا','غدا','بتي','مرتي')}
VB={k:{} for k in IDX}
for l in open(H+'verbs.txt'):
  if l[0]=='#' or '|' not in l:continue
  p=l.strip().split('|')
  for k in IDX:
    t=VO[k].get(p[0],p[BASE[k]])
    if t=='=':t=p[0]
    for a,b in expand(*p[0].split('/'),*t.split('/')).items():VB[k].setdefault(a,b)
for k in VB:
  for w in 'مرق كلم زعل عمل عمله عملك عملهم عملكم عملي خت ختم سوى مشي عبر شرط حبك رقد زعله قع لحق عد أمرق مسك جري نوم رمي'.split():
    if w not in('مرق','كلم','خت','سوى','رقد','عبر','لحق','مسك','زعل') :VB[k].pop(w,None)
PERF=set()
def perfset():
  for src in(marked,fresh):
    for k in src:
      for c in src[k]:
        for v in c:
          for m in re.finditer('(?<!'+AR+')و?ما (¬?)('+AR+'+)',v):
            if m[1]:continue
            PERF.add(m[2])
IMPF=set()
for k in marked:
  for c in marked[k]:
    for v in c:
      for m in re.findall('¬('+AR+'+)',v):IMPF.add(m)
SC=collections.Counter()
for k in marked:
  for c in marked[k]:
    for v in c:SC.update(re.findall(AR+'+',v))
SC.update(S)
def isverb(w):
  if not w or w in NONV:return False
  x=w.replace('¥','')
  if w!=x:return True
  if x in IMPF or (x[0] in 'يتن' and len(x)>3 and ('ي'+x[1:] in IMPF or 'ت'+x[1:] in IMPF)) or x[0]=='أ' and 'ي'+x[1:] in IMPF:return True
  if x.endswith('وا'):return True
  if x.endswith('ت') and SC[x[:-1]+'وا']+SC[x[:-2]+'وا']>1:return True
  if SC[re.sub('ى$','',x)+'وا']>1:return True
  if x.endswith(('ني','ناه','توه','وه','اه')) and len(x)>4:return True
  if re.search('(ه|ها|هم|نا|ك|كم)$',x) and SC[re.sub('(ه|ها|هم|نا|ك|كم)$','',x)+'وا']>1 and SC[re.sub('(ه|ها|هم|نا|ك|كم)$','',x)]>1:return True
  return False
NONV=set('زول راجل حاجة حد في فيه فيها هو هي هم أنا إنت إنتو نحنا زي من عشان دا دي عندو عنده عندها عندهم عندك عندكم عندي عندنا قدر كان بس حسب كل على علي عليه عليها ليك ليه ليها ليهم لينا ليكم لي معاه معاهم داير دايرين عارف عارفين ملك كهنة نبي ود ولد بعيد كتير واحد تحت بعد قدام بين غير شر خير سلام أكل موية لحم لو إن ليهو تاني كويس ممكن لازم'.split())-{'كان','قدر'}
NOTNEG={'زي','محل','كل','بعد','قبل','كيف','وين','متل','حسب','مهما','طول','قدر','وقت','على','من','لمن','مثل','يا','بقدر','زيما','ريثما','وشنو','شنو','ياتو','فوق','تحت','بين','غير','أكتر','عن','بي','في','ب','أول','ل','حالما','منو'}
# interdental restoration
def inter():
  a=json.load(open('/root/w/x-bibles-now/ar.json'))['v'];V='[\u064b-\u0652\u0670]';C=collections.Counter()
  for b in a.values():
    for c in b:
      for v in c:C.update(re.findall('[\u0621-\u064a\u0671]+',re.sub(V,'',v or '')))
  o={}
  for w,n in C.items():
    if 'ث' in w or 'ذ' in w:
      x=w.replace('ث','ت').replace('ذ','د')
      if C[x]*2<n and n>=2 and w[0] not in 'وف':o[x]=w
  return o
INT=inter()
DO=set()
for l in open('/root/w/apd/words.txt'):
  for x in l.rstrip('\n').split('|'):
    if ' ' in x:
      z=x.split(' ',1)[1]
      for q in z.split():
        if q.endswith('و') and q not in KEEPW and q not in('إنو','لأنو','ياتو') and len(q)>2:DO.add(q)
DO|={'ولدو','عنو'};DO-=set('وهو فهو ولو فلو وأبو وأخو'.split());DO-={'برضو','منو','شنو'}
def fut(v,code):
  # v: imperfect stem without b
  one=v[0]=='أ'
  pre=CFG[code]['fut']
  if pre.endswith(' '):return pre+v
  return pre+('ا'+v[1:] if one and pre!='ب' else v[1:] if one else v)
def alg(v):
  if v[0]=='أ':return 'ن'+v[1:]
  if v[0]=='ن' :
    m=re.match('^(ن.+?)(ه|ها|هم|ك|كم)?$',v)
    b,s=m[1],m[2] or ''
    if len(b)<3:b,s=v,''
    b=re.sub('[يى]$','',b)
    return b+('وا' if not s else 'و'+s)
  return v
ALGSUF={'ليه':'ليه','ليها':'ليها','ليهم':'ليهم','ليك':'ليك','ليكم':'ليكم','لينا':'لينا','لي':'لي'}
PRON={'ليه':'له','ليها':'لها','ليهم':'لهم','ليك':'لك','ليكم':'لكم','لينا':'لنا','لي':'لي'}
PR2={ # apc,arq,aec,ayn
'معاه':('معه','معاه','معاه','معه'),'معاها':('معها','معاها','معاها','معها'),'معاهم':('معهم','معاهم','معاهم','معهم'),'معاك':('معك','معاك','معاك','معك'),'معاكم':('معكم','معاكم','معاكم','معكم'),'معاي':('معي','معايا','معاي','معي'),'معانا':('معنا','معانا','معانا','معنا'),
'بيه':('فيه','بيه','بيه','به'),'بيها':('فيها','بيها','بيها','بها'),'بيهم':('فيهم','بيهم','بيهم','بهم'),'بيك':('فيك','بيك','بيك','بك'),'بيكم':('فيكم','بيكم','بيكم','بكم'),'بي':('ب','ب','ب','ب'),
'أبوي':('أبي','بويا','أبوي','أبي'),'أخوي':('أخي','خويا','أخوي','أخي'),'منّه':('منه',)*4,'منّي':('مني',)*4,
'وراه':('وراه','موراه','وراه','بعده'),'ليلة':('ليلة',)*4,'أبهات':('آباء',)*4,'أبهاتهم':('آباءهم',)*4,'أبهاتنا':('آباءنا',)*4,'أبهاتكم':('آباءكم',)*4,'أبهاته':('آباءه',)*4,'أبهاتك':('آباءك',)*4,'أبهاتي':('آبائي',)*4,
'مرته':('مرته','مرته','مرته','مرته'),'بته':('بنته','بنته','بته','بنته'),'وشه':('وشه','وجهه','وشه','وجهه'),'مش':('مو','ماشي','مش','مش'),
'عمرو':('عمره',)*4,'عمره':('عمره',)*4,'كلو':('كله',)*4,'أخوان':('إخوة','خاوة','إخوات','إخوة'),'إخوان':('إخوة','خاوة','إخوات','إخوة'),
'عننا':('عنا',)*4,'أبا':('أبا',)*4}
SUBJ1={'¬أ':0}
def KAF(m):
  w=m[1]
  return 'زي '+w if SC[w]>=8 and SC['ك'+w]<=max(4,SC[w]//20) and w[0] not in 'ا' and 'ك'+w not in CV and 'ك'+w not in PERF and not w.endswith(('وا','ت')) and not (w[0] in 'لبتسمر' and SC['ال'+w]==0) else m[0]
def dial(v,code):
  ci=CFG[code]['pr'];T=TB[code];V=VB[code]
  v=re.sub('(?<!'+AR+')(و?)س(?=[يتن]'+AR+'{3})('+AR+'+)',lambda m:(m[1]+'ح'+m[2]) if m[2] in IMPF or 'ي'+m[2][1:] in IMPF or re.search('.{4}(نا|كم|هم|ني|ها|ون|وا)$',m[2]) else m[0],v)
  v=re.sub('(?<!'+AR+')([وف]?)ح (?=[يتنأا])',r'\1ح',v)
  v=re.sub('(?<!'+AR+')ما (لي|ليك|ليهو|ليه|ليها|ليهم|لينا|ليكم) (?!¤)',lambda m:'ما عند'+{'لي':'ي','ليك':'ك','ليهو':'ه','ليه':'ه','ليها':'ها','ليهم':'هم','لينا':'نا','ليكم':'كم'}[m[1]]+' ',v)
  v=re.sub('(و(?:أما )?ال'+AR+'+) وح(?=[يت])',r'\1 ح',v).replace('¬توكل على','اتكل على')
  v=re.sub('(?<!'+AR+')ك('+AR+'{3,})',KAF,v)
  v=v.replace('كل شنو حق','كل §صحيح').replace('كل شنو ','كل §').replace('كل منو ','كل §').replace('اتأدى ¤ كل سلطان','اتأدى لي كل سلطان')
  if '؟' in v:v=re.sub('((?:^|[«.؟:،!] ?)و?)من (?=§?¬?[يتن]|¬|هو|ح[يت]|بي)',r'\1منو ',v)
  tk=list(W.finditer(v));o=[];last=0;n=len(tk);i=0
  st=[]
  for m in tk:st.append([v[last:m.start()],m[0]]);last=m.end()
  tail=v[last:]
  neg=False;out=[]
  for i,(gp,w) in enumerate(st):
    if gp!=' ' :neg=neg and gp==''
    nx=st[i+1][1] if i+1<n and st[i+1][0]==' ' else ''
    pw=st[i-1][1] if i and gp==' ' else ''
    rel='';b=False;p=''
    out.append(gp)
    if gp=='' and i and re.match('^[وف]$',st[i-1][1]):pass
    if w=='¤':
      if nx.startswith('ال'):out.append('¤')
      else:out.append('¤')
      neg=False;continue
    if w.startswith('§'):
      rel='اللي ';w=w[1:]
      if not w:out.append(rel.strip()+(' ' if nx=='' else ''));continue
    if w.startswith('¬'):b=True;w=w[1:]
    m=re.match('^([وف])(?=.{2,})',w)
    f=False
    if not b:
      m=re.match('^([وف]?)ح([يتنأ]'+AR+'{2,})$',w)
      if m and (m[2] in IMPF or 'ي'+m[2][1:] in IMPF or 'ي'+m[2][1:].replace('أ','ا') in IMPF or m[2][0] in 'يت' and len(m[2])>3 and m[2][:2] in('يت','يك','يج','يس','يق','تك','تق','تت','تش','يش','يا','تا') and not re.match('حيت|حيات',w[len(m[1]):]) or w[len(m[1]):len(m[1])+3]=='حيت') and w not in('حياة','حيات','حياته','حيوان','حيوانات','حنان','حنانيا','حناني','حتى'):p=m[1];w=m[2];f=True;b=True
      if f and w[0]=='ا':w='أ'+w[1:]
    x=w
    y=None
    if x in DO:x=(x[:-1] if x.endswith('هو') else x[:-1]+'ه')
    elif x[:1]=='و' and x[1:] in DO:x=x[:-1] if x.endswith('هو') else x[:-1]+'ه'
    if x in CL:y=CL[x]
    elif x in CV:y=CV[x]
    elif x[0] in 'وف' and x[1:] in CV and len(x)>3 and SC[x[1:]]>=1 and x not in('وضعت','وضع','وجد','وجدت','وجدوا','وقع','فجد','فعل','فعلت','فعلوا','وجدنا','فعلنا'):y=x[0]+CV[x[1:]]
    if y is None and not b and x not in PR2:y=nominal(x,CL)
    if y is not None:x=y
    if x[:2] in('ول','فل') and x[2:] in('أبوي','أخوي'):p=x[:2];x=x[2:]
    elif x[:1] in 'لب' and x[1:] in('أبوي','أخوي'):p=x[:1];x=x[1:]
    if x[:1] in 'وف' and x[1:] in PR2 or x[1:] in PRON and x[0] in 'وف':p=x[0];x=x[1:]
    if x in PRON:
      z=(ALGSUF if code=='arq' else PRON)[x]
      if x=='ليه' and code=='arq':z='ليه'
      out.append(p+rel+z);neg=False if z else neg;continue
    if x in PR2:
      z=PR2[x][ci]
      if x=='بي' and (not nx or nx[0]=='و' and nx[:4] not in('واحد','ولد','وقت')or nx in('في','من','عشان','زي','لأنو','ما','على')):
        out.append(p+rel+'بي');neg=False;continue
      if x=='بي' and nx=='أنا':out.append(p+rel+'بي');neg=False;continue
      if x=='بي':
        out.append(p+rel+'ب¦');continue
      if neg and x=='معاه' :pass
      out.append(p+rel+z);neg=False;continue
    if w=='ل\u0650يه':x='ليه'
    if w=='ول\u0650يه':p='و';x='ليه'
    if w=='إنت¥':x='إنتو'
    if w=='وإنت¥':p='و';x='إنتو'
    if x=='ما' or x in('وما','فما'):
      isn=pw.lstrip('§') not in NOTNEG and pw.lstrip('§')[1:] not in {'وين','كيف','زي','كل','محل'} and not (nx=='')
      z=x
      if isn:
        nn=nx.lstrip('§¬')
        if nn=='في':
          z=x[:-2]+CFG[code]['nofi']
          out.append(rel+z);neg='skip';continue
        if nx.startswith('¬') or isverb(nn) or nn in V or nn in CV:neg='v'
        elif nn in('عنده','عندو','عندها','عندهم','عندك','عندكم','عندي','عندنا','ليه','ليها','ليهم','فيه','فيها','فيهم','معاه','معاهم'):neg='v'
        elif nn[:2]=='ال' or nn in NONV or nn in('عارف','ماشي','ضد'):
          z=x[:-2]+CFG[code]['no']
      out.append(rel+z);continue
    if neg=='skip':
      neg=False;out.pop();continue
    # verbs
    if x in('ولكن',):x='لكن'
    if x[:1] in 'وف' and x[1:] in T and x[1:] in FUNC and x not in T:p=x[0];x=x[1:]
    if x=='عشان' and code=='arq' and not(nx[:1]=='¬' or nx in IMPF or 'ي'+nx[1:] in IMPF and nx[:1] in 'أنت' or nx in('ما','كل','يكون','تكون') or isverb(nx) and nx[:1] in 'يتنأ'):
      out.append(p+rel+('على جال' if nx else 'على جال'));neg=False;continue
    if pw=='ما' and x in('بت',):out.append(x);neg=False;continue
    if x in V:x=V[x];vb=True
    elif x[0] in 'وف' and x[1:] in V and len(x)>3 and x not in('وادي','وقع','وقعت','وقعوا','فتش','فتشوا','فتشت'):x=x[0]+V[x[1:]];vb=True
    else:
      vb=b
      if x in('داير','دايرة','دايرين') or x[0]in'وف' and x[1:] in('داير','دايرين'):
        if x[0] in 'وف':p=x[0];x=x[1:]
        q=nx.lstrip('¬')[:1];pl_=x=='دايرين'
        prev=' '.join(s for g_,s in st[max(0,i-3):i])
        per='1' if q=='أ' or 'أنا' in prev.split() else '2' if q=='ت' or re.search('إنت|كنت',prev) else '3'
        if pl_ and q=='ن':per='1'
        w3=CFG[code]['want'];z=w3[{'1':0,'2':1,'3':2}[per]+(3 if pl_ else 0)] if not(per=='3' and x=='دايرة') else w3[6]
        _={'apc':{'1':'بدنا' if pl_ else 'بدي','2':'بدكم' if pl_ else 'بدك','3':'بدهم' if pl_ else 'بدها' if x=='دايرة' else 'بده'}[per],
           'arq':0,'aec':0,'ayn':{'1':'نشتي' if pl_ else 'أشتي','2':'تشتوا' if pl_ else 'تشتي','3':'يشتوا' if pl_ else 'تشتي' if x=='دايرة' else 'يشتي'}[per]}
        out.append(p+rel+z+('ش' if neg=='v' and CFG[code]['sh'] else ''));neg=False;continue
      z=T.get(x)
      if z is None and not b:z=nominal(x,T)
      if z is not None:x=z
      elif not b and x.endswith('¥'):pass
    if b and x:
      if x[0] not in 'يتنأ':pass
      elif f:x=fut(x,code)
      elif code=='arq':x=alg(x)
      elif not CFG[code]['pres']:pass
      else:
        if x[0]=='أ':x='ب'+(x[1:] if len(x)>2 else x[1:])
        elif x[0]=='ن' and code=='apc':x='من'+x[1:]
        else:x='ب'+x
    elif code=='arq' and x[0] in 'أن' and len(x)>3 and (x in IMPF or 'ي'+x[1:] in IMPF) and SC[x+'وا']==0 and x not in NOI and not w.startswith('أدي') and not x.startswith('ال'):
      x=alg(x)
    x=x.replace('¥','وا')
    if CFG[code]['int']:
      m=re.match('^([وف]?(?:ال|لل|ب|ل)?)(.{3,})$',x) or re.match('()(.*)',x)
      for q in(m[2],) if m[1] else (x,):
        if q in INT and q not in KEEPT:x=x[:len(x)-len(q)]+INT[q];break
    if neg=='v' and CFG[code]['sh'] and x and not x.endswith('ش'):
      x=re.sub('وا$','و',x);x=re.sub('ى$','ا',x);x+='ش'
    neg=False
    out.append(p+rel+x)
  s=''.join(out)+tail
  L=AR
  s=re.sub('ب¦ ال(?='+L+')','بال',s);s=re.sub('ب¦ (?='+L+')','ب',s);s=s.replace('¦','')
  s=re.sub('¤ لل',' لل',s)
  s=re.sub('¤ ال(?='+L+')','لل',s);s=re.sub('¤ (?='+L+')','ل',s).replace('¤','ل').replace('¥','وا')
  s=re.sub('(?<!'+L+')لللل','لل',s)
  s=s.replace('§ ','اللي ')
  s=s.replace('لللي','للي').replace('ل\u0650يه','ليه')
  s=re.sub(B+'إنو'+E,TB[code]['إنو'],s);s=re.sub(B+'لمن'+E,TB[code]['لمن'],s)
  s=re.sub('  +',' ',s).replace(' ،','،').replace(' .','.')
  for a,b_ in CFG[code].get('post',[]):s=re.sub(a,b_,s)
  return s.strip()
KEEPT=set('تاني تانية ثاني دار ديار دم دا دي در'.split())
NOI=set('أكل أخد أمر أرض أول أحد أيام أمة أحسن أكبر أكتر أعظم نار ناس نبي نفس نور نهر نسل نعمة نحنا نهار نوح نزل نادى نص نجا نحاس أبو أخو أهل ألف أم نساء نصيب نفسه نفسي نفسك نفسهم نزلت نزلوا أصغر أقوى أعلى أسفل أقل أبعد أقرب أحكم أعمال أولاد أسمع نبيع أخير أصل أمير أجرة أسد أساس أبيض أسود نضيف نجس نظر نسي نقص نبات نجم نجوم نسر نمر أحرق أهلك أقام أرسل أعلن أعطى أبطل أكرم أغلق أسلم أصاب أفرز أفنى أمان أمين أنفس أصنام'.split())
B='(?<!'+AR+')';E='(?!'+AR+')'
POST={
'apc':[('يا نيال','نيال'),(B+'قال له'+E,'قال له'),('كل شي'+E,'كل شي'),(B+'الهاد','هاد')],
'arq':[(B+'كل حاجة'+E,'كلش'),(B+'لبلي','ل اللي')],
'aec':[(B+'مش في'+E,'مفيش')],
'ayn':[(B+'كل شي'+E,'كل شي')]}
NAME={'apc':'apc','arq':'arq','aec':'aec','ayn':'ayn'}
M={b:([[nfresh(v) for v in c] for c in fresh[b]] if b in FRESH else marked[b]) for b in marked}
if __name__=='__main__':
  codes=[a for a in sys.argv[1:] if a in IDX] or list(IDX);refs=[a for a in sys.argv[1:] if a not in IDX]
  if refs:
    for r in refs:
      b,cv=r.rsplit(' ',1);c,v=cv.split(':');a,z=(v.split('-')+[v])[:2]
      for j in range(int(a),int(z)+1):
        t=M[b][int(c)-1][j-1];print(b[:4],c,j,t)
        for k in codes:print('   ',k,dial(t,k))
  else:
    for k in codes:
      o={b:[[dial(v,k) for v in c] for c in M[b]] for b in M}
      json.dump({'v':o,'gaps':[],'merged':[]},open(f'/root/w/out/{k}.json','w'),ensure_ascii=False)
      print(k,sum(len(c) for b in o.values() for c in b),sum(1 for b in o.values() for c in b for v in c if not v or re.search('[§¬¤¥¦]',v)))
