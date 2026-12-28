import json,re,sys,collections
Z='\u200c'
V=json.load(open('/root/w/x-bibles-now/fa.json'))['v'];C=json.load(open('/root/w/fa-freq.json'))
# past : present stem(s) : key ; targets: aiq past/pres/3sg , luz past/3sgpast/pres
VB='''کرد کن کرد|نمود نمای کرد|ساخت ساز ساخت|گردانید گردان کرد|فرمود فرمای گفت|گفت گوی گفت|رفت رو رفت|آمد آی آمد|شد شو شد|گشت گرد شد|گردید گرد شد|داشت دار داشت|داد ده داد|دید بین دید|شنید شنو شنید|خورد خور خورد|گرفت گیر گرفت|زد زن زد|آورد آور آورد|برد بر برد|خواست خواه خواست|توانست توان توانست|دانست دان دانست|یافت یاب یافت|گذاشت گذار گذاشت|گذارد گذار گذاشت|نهاد نه گذاشت|نشست نشین نشست|ایستاد ایست ایستاد|افتاد افت افتاد|مرد میر مرد|کشت کش کشت|کشید کش کشید|ریخت ریز ریخت|شکست شکن شکست|بست بند بست|سوخت سوز سوخت|سوزانید سوزان سوزاند|نوشت نویس نوشت|خواند خوان خواند|خوابید خواب خوابید|رسید رس رسید|رسانید رسان رساند|فرستاد فرست فرستاد|گذشت گذر گذشت|گذرانید گذران گذراند|پرسید پرس پرسید|ترسید ترس ترسید|گریخت گریز گریخت|پوشید پوش پوشید|پوشانید پوشان پوشاند|شست شوی شست|فهمید فهم فهمید|ماند مان ماند|بخشید بخش بخشید|انداخت انداز انداخت|دوید دو دوید|گشود گشای باز_کرد|پذیرفت پذیر قبول_کرد|فروخت فروش فروخت|خرید خر خرید|کاشت کار کاشت|نوشید نوش خورد|زایید زای زایید|شناخت شناس شناخت|طلبید طلب طلبید|رهانید رهان خلاص_کرد|آموخت آموز یاد_گرفت|افزود افزای زیاد_کرد|زیست زی زندگی_کرد|نگریست نگر نگاه_کرد|پنداشت پندار خیال_کرد|گذاشت گذار گذاشت|پاشید پاش پاشید|سنجید سنج سنجید|چرید چر چرید|بارید بار بارید|بارانید باران باراند|رویید روی سبز_شد|لرزید لرز لرزید|نواخت نواز زد|درید در پاره_کرد|برید بر برید|سپرد سپار سپرد|گزید گزین گزید|افراشت افراز افراشت|انگیخت انگیز انگیخت|گریست گری گریه_کرد|آفرید آفرین خلق_کرد|ورزید ورز کرد|بوسید بوس بوسید|گسترانید گستران پهن_کرد|گماشت گمار گماشت|دزدید دزد دزدید|خرامید خرام گشت_زد|شمرد شمار شمرد|چسبید چسب چسبید|بلعید بلع قورت_داد|آمرزید آمرز بخشید|جست جوی جست|راند ران راند|سرایید سرای خواند|پیمود پیمای پیمود|آزمود آزمای امتحان_کرد|برانگیخت برانگیز برانگیخت|شتافت شتاب شتاب_کرد|شکافت شکاف شکافت|آورد آر آورد|وزید وز وزید|خیزانید خیزان بلند_کرد|ربود ربای ربود|آشامید آشام خورد|اندیشید اندیش فکر_کرد|مالید مال مالید|پرید پر پرید|چرانید چران چراند|ترسانید ترسان ترساند|افکند افکن انداخت|کوچانید کوچان کوچ_داد|جوشید جوش جوشید|جوشانید جوشان جوشاند|دمید دم دمید|دروید درو درو_کرد|خزید خز خزید|پرداخت پرداز پرداخت|نامید نام نام_ماند|تاخت تاز تاخت|لغزانید لغزان لغزاند|انجامید انجام آخر_شد|چشید چش چشید|شتابانید شتابان دواند|چکانید چکان چکاند|شناسانید شناسان معلوم_کرد|پرورد پرور کلان_کرد|زاد زا زایید|بلعید بلع قورت_داد|خوابانید خوابان خواباند|خواباند خوابان خواباند|آگاهانید آگاهان خبر_کرد|پرستید پرست عبادت_کرد|پیوست پیوند پیوست|پیچید پیچ پیچید|چید چین چید|خندید خند خندید|جنگید جنگ جنگید|کوبید کوب کوبید|کوفت کوب کوبید|کند کن کند|روبید روب جارو_کرد|شورید شور شورش_کرد|لغزید لغز لغزید|نازید ناز ناز_کرد|بالید بال ناز_کرد|رنجید رنج آزرده_شد|رنجانید رنجان آزار_داد|رقصید رقص رقصید|غلطانید غلطان غلطاند|جنبید جنب جنبید|جنبانید جنبان جنباند|خشکید خشک خشک_شد|خشکانید خشکان خشک_کرد|پیراست پیرای پاک_کرد|آراست آرای جور_کرد|آمیخت آمیز قاطی_کرد|آویخت آویز آویزان_کرد|آرامید آرام آرام_شد|سپرد سپر سپرد|فشرد فشار فشار_داد|دوخت دوز دوخت|پخت پز پخت|تابید تاب تابید|ریخت ریز ریخت|تراشید تراش تراشید|پسندید پسند خوش_کرد|کوشید کوش کوشش_کرد|درخشید درخش درخشید|شنوانید شنوان خبر_داد|خورانید خوران خوراند|نوشانید نوشان خوراند|رویانید رویان سبز_کرد|لیسید لیس لیسید|شایست شای باید|گنجید گنج جای_شد|گسست گسل پاره_کرد|پراکند پراکن تیت_کرد|گنجانید گنجان جای_کرد|نشانید نشان نشاند|نشاند نشان نشاند|دوانید دوان دواند'''
PRES=['م','ی','د','یم','ید','ند'];PAST=['م','ی','','یم','ید','ند'];P3={}
PF=['ام','ای','','ایم','اید','اند']
F={}
BAD=set('مرد زن بر کار دار بند خواب گیر رود دهم آرد خرد نه بار باران ران دان مان روی پوش ترس دو سوز پرس نوش زی در برد؟ کشم روم روند؟ دوم دری باری کاری بندی زنی بری مردم مردی گری خوابی تابی کاری بخش بخشی کشی مهری نهم نهی دهی؟ سازی جویی شمار نماز آموز نگر خری نشین نمای سرای گوی جوی شوی فرمای رسان ده بین خوان خور رو گرد بندم بندند نواز بوس دزد دزدی یاب بارید دوید؟ گردی گردیم؟ شناس بردی نبرد شست؟ برید؟ تاب گزین آور؟ نهد؟ طلب توان توانی زند؟ دارم؟ گردن مانند کشت'.replace('؟','#').split())
BAD={x for x in BAD if '#' not in x}|{'درد','دردم','دردی','دردش','بالد','بالید','بالی','بالم','دری','دریم','آرامی','برنج','جنگی','خشکی','نامی','دود','پری','مزید','سپری','گردان','بینی','دوی','کارد','نتوان','کاری','خشک','جوش','خزی','رقص','چین','چینی','پزی'}
def add(w,t):
  if w in BAD:return
  F.setdefault(w,t)
PX={'بر':'بر','در':'در','باز':'باز','فرو':'فرو','وا':'وا','فرود':'فرود'}
def gen(ps,pr,key,px=''):
  v=pr[:-1] if pr.endswith('ی') else pr
  vow=pr[0] in 'آ'
  def st(neg):  # stem after b/n/m
    return ('ی'+'ا'+pr[1:]) if pr[0]=='آ' else ('ی'+pr[1:] if pr[0]=='ا' and len(pr)>2 and pr[:2] in('اف','ان') else pr)
  for i,e in enumerate(PRES):
    a=pr+e
    if pr.endswith('ی') and e in('ی','یم','ید'):a=[pr+e,v+'یی' if e=='ی' else v+e]
    else:a=[a]
    for x in a:
      b=st(0)+x[len(pr):] if len(x)>=len(pr) else x
      for m in('می'+Z,'می','همی'+Z):add(px+m+x,(key,'pres',i,0,px))
      for m in('نمی'+Z,'نمی'):add(px+m+x,(key,'pres',i,1,px))
      if not(len(pr)<3 and px=='' and x in('کند#',)):add(px+x,(key,'subj',i,0,px))
      add(px+'ب'+b,(key,'subj',i,0,px));add(px+'ن'+b,(key,'subj',i,1,px));add(px+'م'+b,(key,'subj',i,1,px))
      if x!=pr+e:continue
  for w,n in((('ب'+st(0)),0),('م'+st(0),1),('ن'+st(0),1)):
    for y in {w,w[:-1] if pr.endswith('ی') else w}:
      if len(y)>2 or y in('مکن',):add(px+y,(key,'imp',1,n,px))
  if px or ps in('کرد','نمود','ساخت','گردانید','شد','داد#'):
    add(px+(v if v!='نما' else 'نما'),(key,'imp',1,0,px))
  P3[px+ps]=(key,'past',2,0,px)
  for y in(px+ps,px+'ن'+ps):F.pop(y,None)
  sp=('یا'+ps[1:]) if ps[0]=='آ' else('ی'+ps[1:] if ps[:2] in('اف','ان') else ps)
  for i,e in enumerate(PAST):
    add(px+ps+e,(key,'past',i,0,px));add(px+'ن'+sp+e,(key,'past',i,1,px));add(px+'ب'+sp+e,(key,'past',i,0,px))
    for m in('می'+Z,'می'):add(px+m+ps+e,(key,'ipf',i,0,px));add(px+'ن'+m+ps+e,(key,'ipf',i,1,px))
  for i,e in enumerate(PF):
    for pp,n in((ps+'ه',0),('ن'+sp+'ه',1)):add(px+pp+(Z+e if e else ''),(key,'perf',i,n,px))
  add(px+ps+'ن',(key,'inf',0,0,px));add(px+'ن'+sp+'ن',(key,'inf',0,1,px))
rows=[x.split() for x in VB.split('|')]
F.update({'برخاست':('برخاست','past',2,0,'')})
F.pop('برخاست')
for ps,pr,k in rows:gen(ps,pr,k)
for px,ps in(('بر','گشت'),('بر','گردید'),('بر','آمد'),('بر','آورد'),('بر','داشت'),('بر','گرفت'),('بر','افراشت'),('بر','گزید'),('بر','خورد'),('بر','گردانید'),('بر','کند'),('در','آمد'),('در','آورد'),('در','گذشت'),('باز','گشت'),('باز','داشت'),('باز','آورد'),('فرو','ریخت'),('فرو','رفت'),('فرو','برد'),('در','یافت'),('وا','گذاشت'),('باز','گردانید'),('بر','پا')):
  for a,b,k in rows:
    if a==ps:gen(a,b,{'گشت':'گشت','گردید':'گشت','گردانید':'گرداند','گزید':'گزید'}.get(a,k),px)
gen('خاست','خیز','خاست','بر');gen('خاست','خیز','خاست','')
for w in('خاست','خیز','خیزد'):F.pop(w,None)
F.update({'برو':('رفت','imp',1,0,''),'بیا':('آمد','imp',1,0,''),'مبادا':None,'بگو':('گفت','imp',1,0,''),'باش':('بود','imp',1,0,''),'مباش':('بود','imp',1,1,''),'مُرد':('مرد','past',2,0,''),'کُشت':('کشت','past',2,0,''),'بُرد':('برد','past',2,0,''),'شو':('شد','imp',1,0,''),'مشو':('شد','imp',1,1,''),'مرو':('رفت','imp',1,1,''),'مخور':('خورد','imp',1,1,''),'بده':('داد','imp',1,0,''),'مده':('داد','imp',1,1,''),'خورد':('خورد','past',2,0,''),'آورد':('آورد','past',2,0,'')})
F.pop('مبادا')
F['نکند']=('کرد','subj',2,1,'')
F['کند']=('کرد','subj',2,0,'')
gen('خیزانید','خیزان','بلند_کرد','بر');gen('انگیزانید','انگیزان','بلند_کرد','بر');F['بُوَد']=('است','cop',2,0,'')
for i,e in enumerate(PAST):
  F['بود'+e]=('بود','past',i,0,'');F['نبود'+e]=('بود','past',i,1,'');F['می'+Z+'بود'+e]=('بود','past',i,0,'')
for i,e in enumerate(PRES):
  F['باش'+e]=('بود','subj',i,0,'');F['نباش'+e]=('بود','subj',i,1,'');F['مباش'+e]=('بود','subj',i,1,'')
  F['می'+Z+'باش'+e]=('است','cop',i,0,'');F['نمی'+Z+'باش'+e]=('است','cop',i,1,'')
for w,i,n in(('هستم',0,0),('هستی',1,0),('است',2,0),('هست',2,0),('هستیم',3,0),('هستید',4,0),('هستند',5,0),('نیستم',0,1),('نیستی',1,1),('نیست',2,1),('نیستیم',3,1),('نیستید',4,1),('نیستند',5,1)):F[w]=('است','cop',i,n,'')
F['بشوید']=('شست','subj',2,0,'');F['بشوی']=('شست','imp',1,0,'');F['بشویند']=('شست','subj',5,0,'')
F['بوده']=('بود','perf',2,0,'')
FU={'خواه'+e:(i,0) for i,e in enumerate(PRES)};FU.update({'نخواه'+e:(i,1) for i,e in enumerate(PRES)})
# ---- pivot words
def P(t):return dict(x.split('=',1) for x in t.replace('\n','|').split('|') if '=' in x)
PV=P(open('/root/w/pers/pivot.txt').read())
TG={k:P(open(f'/root/w/pers/{k}.txt').read()) for k in('aiq','luz')}
VT={'aiq':P('''گفت=گفت/گفت/گ|رفت=رفت/رفت/ر|آمد=آمد/آمد/یای|شد=شد/شد/ش|داد=داد/داد/د|خواست=خاست/خاست/خای|توانست=تانست/تانست/تان|گذاشت=گذاشت/گذاشت/گذار|نشست=شیشت/شیشت/شین|دانست=فامید/فامید/فام|ماند=ماند/ماند/مان|جست=جست/جست/جوی|شست=شست/شست/شوی|زایید=زایید/زایید/زای'''),
'luz':P('''کرد=کرد/کرد/کن|گفت=گت/گت/گ|رفت=رهت/رهت/ر|آمد=اومد/اومه/یا|شد=وابید/وابی/بو|داد=داد/دا/د|دید=دید/دی/بین|شنید=اشنید/اشنی/شنو|خورد=خرد/خرد/خور|گرفت=گرهت/گرهت/گر|زد=زد/زه/زن|آورد=اورد/اورد/یار|خواست=خاس/خاس/خا|توانست=ترس/ترس/تر|دانست=دونس/دونس/دون|یافت=جس/جس/جور|گذاشت=نهاد/نها/نه|نشست=نشس/نشس/شین|ایستاد=واستاد/واستا/ویس|افتاد=افتاد/افتا/اف|سوخت=سهت/سهت/سوز|ریخت=رخت/رخت/ریز|ماند=موند/موند/مون|خواند=خوند/خوند/خون|فرستاد=فرستاد/فرستا/فرس|شکست=شکس/شکس/شکن|بست=بس/بس/بن|شست=شس/شس/شور|گریخت=گروخت/گروخت/گروز|خوابید=خوسید/خوسی/خوس|پرسید=پرسید/پرسی/پرس|دوید=دوید/دوی/دو|برید=برید/بری/بر|خاست=ساد/سا/س|شناخت=شناخت/شناخت/شناس|گشت=گشت/گشت/گرد''')}
PR0={r[2]:(r[0] if r[2] in(r[0],) else r[2],r[1]) for r in reversed(rows)}
for r in rows:
  if r[0]==r[2]:PR0[r[2]]=(r[0],r[1])
PR0.update({'سوزاند':('سوزاند','سوزان'),'رساند':('رساند','رسان'),'گذراند':('گذراند','گذران'),'پوشاند':('پوشاند','پوشان'),'باراند':('باراند','باران'),'گرداند':('گرداند','گردان'),'گشت':('گشت','گرد'),'خاست':('خاست','خیز')})
def parts(key,k):
  if key in VT[k]:return VT[k][key].split('/')
  ps,pr=PR0[key];x=ps
  if k=='luz':
    if ps.endswith('اند'):ps=ps[:-3]+'وند';pr=pr[:-2]+'ون' if pr.endswith('ان') else pr
    x=ps[:-1] if ps.endswith(('ید',)) and len(ps)>3 else ps
  return [ps,x,pr]
E1=['م','ی','','یم','ین','ن'];E2=['م','ی','ه','یم','ین','ن']
def verb(t,k,light=False):
  key,tn,i,n,px=t
  if '_' in key:
    a,b=key.split('_');return a+' '+verb((b,tn,i,n,''),k,True)
  p=''
  if px:p={'aiq':px,'luz':{'بر':'ور','باز':'وا','در':'در','فرو':'فرو','وا':'وا'}[px]}[k]
  if key=='است':
    if k=='aiq':return (['نیستم','نیستی','نیسته','نیستیم','نیستین','نیستن'] if n else ['هستم','هستی','است','هستیم','هستین','هستن'])[i]
    return (['نیسم','نیسی','نی','نیسیم','نیسین','نیسن'] if n else ['هسم','هسی','هس','هسیم','هسین','هسن'])[i]
  if key=='بود':
    if tn in('past','ipf'):
      s=(['بودم','بودی','بود','بودیم','بودین','بودن'] if k=='aiq' else ['بیدم','بیدی','بی','بیدیم','بیدین','بیدن'])[i];return ('ن' if n else '')+s
    if tn=='perf':return ('ن' if n else '')+{'aiq':['بوده'+Z+'م','بوده'+Z+'ی','بوده','بوده'+Z+'یم','بوده'+Z+'ین','بوده'+Z+'ن'],'luz':['بیدمه','بیدیه','بیده','بیدیمه','بیدینه','بیدنه']}[k][i]
    if tn=='fut':return ('نخاد ' if n else 'خاد ')+'بود'+E1[i] if k=='aiq' else ('نی'+Z if n else 'ای'+Z)+'بو'+['م','ی','','یم','ین','ن'][i]
    if tn=='imp':return ('ن' if n else '')+'باش' if k=='aiq' else('نبو' if n else 'بو')
    if tn=='inf':return ('ن' if n else '')+('بودن' if k=='aiq' else 'بیدن')
    return ('ن' if n else '')+('باش'+E2[i] if k=='aiq' else 'بو'+['م','ی','','یم','ین','ن'][i])
  if key=='داشت' and not px and tn in('pres','subj') and k in('aiq','luz'):return ('ن' if n else '')+'دار'+E2[i]
  ps,p3,pr=parts(key,k)
  def pres(i):
    if k=='luz' and pr=='بو':return 'بو'+['م','ی','','یم','ین','ن'][i]
    if pr[-1:]=='ا' or pr.endswith('ای'):
      b=pr.rstrip('ی') if pr.endswith('ای') else pr
      return b+['م','یی','' if k=='luz' else 'یه','ییم','یین','ین'][i]
    if pr.endswith('وی'):return pr[:-1]+['یم','یی','یه','ییم','یین','ین'][i]
    if pr=='نه':return 'نه'+['م','ی','ه','یم','ین','ن'][i]
    return pr+E2[i]
  sub_vow=pr[0]=='ا' or pr[0]=='آ'
  def pre(c):  # b/n + stem
    s=pres(i)
    if s[0]=='آ':return c+'یا'+s[1:]
    if s[0]=='ا' and len(s)>2 and s[1]!='ی':return c+'ی'+s[1:] if k=='aiq' else c+s
    if s[0]=='ی' and k=='aiq':return c+'ی'+s[1:] if s[1]!='ا' else c+s
    return c+s
  if tn=='pres' or (tn=='fut' and k=='luz'):
    if k=='aiq':return p+(' ' if p else '')+('نمی' if n else 'می')+(Z if pres(i)[0] in 'آای' and not pres(i).startswith('یا') else '')+(pres(i)[0:] if not pres(i).startswith('یا') else pres(i)[1:])
    return p+(' ' if p else '')+('نی' if n else 'ای')+Z+pres(i)
  if tn=='fut':
    return p+(' ' if p else '')+('نخاد ' if n else 'خاد ')+(p3 if i==2 else ps+E1[i])
  if tn=='subj':
    if n:return p+pre('ن')
    if key in('کرد','شد') or p:return p+pres(i) if not(p and p=='بر' and pres(i)[0]=='آ') else p+pres(i)
    return pre('ب')
  if tn=='imp':
    sg={'aiq':{'کرد':'کو','گفت':'گو','رفت':'رو','آمد':'یا','داد':'ده','شد':'شو','خواست':'خواه'},'luz':{'کرد':'کن','گفت':'گو','رفت':'رو','آمد':'یو','داد':'ده','شد':'بو','گذاشت':'نه','گرفت':'گر'}}[k].get(key)
    if not sg:sg=pr if not(pr.endswith('ی') and len(pr)>3) else pr
    if sg[0]=='آ' and not p:sg='یا'+sg[1:]
    elif sg[0]=='ا' and len(sg)>2 and not p:sg='ی'+sg[1:]
    if n:return p+'ن'+sg
    return sg if key in('کرد','شد') else p+sg if p else 'ب'+sg
  neg='ن'
  def nn(s):return ('نیا'+s[1:] if s[0]=='آ' else 'نی'+s[1:] if s[0]=='ا' and len(s)>2 and k=='aiq' else 'ن'+s)
  if tn in('past','ipf'):
    s=p3 if i==2 else ps+E1[i]
    if tn=='ipf':return p+(' ' if p else '')+({'aiq':'نمی' if n else 'می','luz':'نی'+Z if n else 'ای'+Z}[k])+(Z if s[0] in 'آا' and k=='aiq' else '')+s
    return p+(nn(s) if n else s)
  if tn=='perf':
    s=ps+'ه'
    if k=='aiq':s=s+['‌م','‌ی','','‌یم','‌ین','‌ن'][i]
    else:s=ps+['مه','یه','ه','یمه','ینه','نه'][i]
    return p+(nn(s) if n else s)
  if tn=='inf':return p+(nn(ps+'ن') if n else ps+'ن')
AR='\u0621-\u0652\u0670-\u06d5\u200c'
W=re.compile('['+AR+']+')
strip=lambda w:re.sub('[\u064b-\u0650\u0652]','',w)
SUF=[('انش','PLX','ش'),('انم','PLX','م'),('انت','PLX','ت'),('انشان','PLX','شان'),('هایشان','PLX','شان'),('هایش','PLX','ش'),('هایم','PLX','م'),('هایت','PLX','ت'),('های','PLE',''),('هایی','PLI',''),('ها','PL',''),('شان','S','شان'),('ش','S','ش'),('م','S','م'),('ت','S','ت'),('ی','S','ی'),('ۀ','EZ',''),('ان','AN','')]
def noun(w,k):
  T=TG[k];x=w
  if w in KEEP:return None
  def look(b):
    if b in PV:
      b2=PV[b];return T.get(b2,b2) if ' ' not in b2 else ' '.join(T.get(q,q) for q in b2.split())
    return T.get(b)
  r=look(w)
  if r is not None:return r
  u=strip(w)
  if u!=w:
    r=look(u)
    if r is not None and u not in('مرد','که'):return r
  for s,t,e in SUF:
    if w.endswith(s) and len(w)-len(s)>=2:
      b=w[:-len(s)];z=b.endswith(Z);b=b.rstrip(Z)
      if t=='S' and (len(b)<2 or w in C and b not in C):continue
      if t=='AN' and b+'ان' not in HUM:continue
      if s[:2]=='ان' and s!='ان' and b+'ان' not in HUM:continue
      if t=='EZ':b=b+'ه'
      m=look(b)
      if t in('S','AN') and (m is None or ' ' in m):continue
      if t=='AN' or t.startswith('PL'):
        m=m or b
        if ' ' in m:continue
        if k=='luz':
          pl=m+Z+'یل'
          return pl+({'ش':'ش','م':'م','ت':'ت','شان':'شون'}.get(e,''))
        c=m.endswith(('ه','ا','و')) or z
        a=m+(Z+'ها' if m.endswith('ه') else 'ا' if not m.endswith(('ا','و')) else 'ها')
        return a+{'PLE':'ی','PLX':'ی'+e if e!='شان' else 'ی'+'شان','PLI':'یی','PL':'','AN':''}[t]
      if m is None:continue
      if t=='EZ':return m if not m.endswith('ه') else m[:-1]+'ۀ'
      if m.endswith('ه') and not m.endswith(('اه','وه')) and e:return m+Z+('ای' if e=='ی' else e)
      if k=='luz' and e=='شان':e='شون'
      return m+e
  if k=='luz' and w in ON:return w[:-2]+'ون' if w.endswith('ان') else w.replace('انه','ونه')
  return None
HUM=set('پسران دختران زنان مردان برادران خواهران پدران مادران بزرگان کودکان بندگان غلامان گناهکاران دشمنان شاگردان'.split())
ON=set('جان نان آسمان باران زبان دندان زمستان تابستان دیوانه نشان گران ارزان مهمان استخوان جوان میدان خندان زندان دکان انسان؟'.replace('؟','#').split())
LIGHTN=set('امر حکم عطا امتناع قسم وعده عهد خلق نظر جمع عمل نازل مقرر معیّن معین قدغن التفات رحم تعلیم تنبیه مبارک خطاب تکلّم احسان سلوک'.split())
def conv(v,k):
  T=TG[k];S=lambda a:T[a]
  v=re.sub('ـ','',v)
  v=re.sub('(?<!['+AR+'])(ن?می) (?=[آ-ی])',r'\1'+Z,v);v=re.sub(' (?=های?(?!['+AR+']))',Z,v)
  v=re.sub(Z+'(ایشان|تو|من|شما|ما|را|است|مکن|مکنید|کن|کنید)(?!['+AR+'])',r' \1',v)
  v=re.sub('(?<!['+AR+'])(بر|در|باز|فرو)(ن?خواه[یدمن]+) (?=['+AR+'])',r'\2 \1',v)
  v=LK.sub(like,v)
  for a,b in PHR:v=re.sub('(?<!['+AR+'])'+a+'(?!['+AR+'])',b,v)
  has2='شما' in v or bool(re.search('(?<!['+AR+'])ای ',v))
  tk=[];last=0
  for m in W.finditer(v):tk.append([v[last:m.start()],m[0]]);last=m.end()
  tail=v[last:];o=[];i=0;n=len(tk)
  while i<n:
    g,w=tk[i];u=w;nx=tk[i+1][1] if i+1<n and tk[i+1][0]==' ' else ''
    pw=tk[i-1][1] if i and g==' ' else ''
    # future
    if w in FU and nx:
      t=P3.get(nx)
      if t:
        pr_,ng=FU[w];o.append(g+verb((t[0],'fut',pr_,ng,t[4]),k));i+=2;continue
      if nx=='بود':o.append(g+verb(('بود','fut',FU[w][0],FU[w][1],''),k));i+=2;continue
      if nx=='مرد' or nx=='برد' or nx=='کشت':o.append(g+verb((nx,'fut',FU[w][0],FU[w][1],''),k));i+=2;continue
    if w in FU and i+2<n and tk[i+1][0]==' ' and tk[i+2][0]==' ' and tk[i+2][1] in P3:
      t=P3[tk[i+2][1]];o.append(g+(noun(nx,k) or nx)+' '+verb((t[0],'fut',FU[w][0],FU[w][1],t[4]),k));i+=3;continue
    if w=='شدید' and not has2:o.append(g+w);i+=1;continue
    if w=='دهم' and pw not in('روز','ماه','سال','بار','یک','','نسل'):w='بدهم'
    t=F.get(w) or F.get(strip(w)) if w not in PV and w not in NV else None
    if t and t[0]=='گفت' and w.replace('می'+Z,'').lstrip('بنم')[:3]=='فرم' and (pw in LIGHTN or pw in('را',)):t=('کرد',)+t[1:]
    if t and t[1]=='pres' and t[2]==4 and w.endswith('ید') and not has2:
      a=re.sub('^ن?می'+Z+'?','',w)
      if a in P3 or t[4]+a in P3:t=(t[0],'ipf',2,t[3],t[4])
    if t and t[0]=='توانست' and nx in P3 and t[1]!='perf':
      o.append(g+verb(t,k)+' '+verb((P3[nx][0],'subj',t[2],0,P3[nx][4]),k));i+=2;continue
    if t and t[0]=='راند' and o and noun('سخن',k) in o[-1]:t=('زد',)+t[1:]
    if t:
      # perfect + است
      if t[1]=='perf' and t[2]==2 and nx in('است','اند','ام','ای','ایم','اید'):
        j={'است':2,'اند':5,'ام':0,'ای':1,'ایم':3,'اید':4}[nx]
        if nx=='ای' and False:pass
        o.append(g+verb((t[0],'perf',j,t[3],t[4]),k));i+=2;continue
      # passive past participle before shod
      o.append(g+verb(t,k));i+=1;continue
    r=noun(w,k)
    if r is None:
      m=re.fullmatch('(ن?می)'+Z+'?(.{2,})(د|ند|ید)',w)
      if m and w not in PV:
        p={'aiq':m[1],'luz':('نی' if m[1]=='نمی' else 'ای')+Z}[k];r=p+m[2]+{'د':'ه','ند':'ن','ید':'ین'}[m[3]]
      elif w.endswith('ند') and len(w)>4 and w[:-2].rstrip(Z) in C and w not in ('خداوند','مانند','فرزند','پیوند','هرچند','سوگند','گزند','بلند','سمند','کمند'):r=w[:-2]+'ن'
      elif w.endswith('ان') and w[:-2] in C and w[:-2]+'ی' in C and C[w]>3 and w not in NOPL:r=w[:-2]+('ا' if k=='aiq' else Z+'یل')
    if r is not None and r.endswith('ا') and w not in PRON and not w.endswith('جای') and not w.endswith(('ا','ی')) and nx and nx not in STOP and nx not in F and nx not in FU:r+='ی'
    o.append(g+(r if r is not None else w));i+=1
  s=''.join(o)+tail
  s=re.sub(' +',' ',s)
  for a,b in POST[k]:s=re.sub('(?<!['+AR+'])'+a+'(?!['+AR+'])',b,s)
  s=re.sub(' +',' ',s);s=re.sub(' ([،.؛:؟»])',r'\1',s)
  return s.strip()
exec(open('/root/w/pers/rules.py').read())
if __name__=='__main__':
  codes=[a for a in sys.argv[1:] if a in TG] or list(TG);refs=[a for a in sys.argv[1:] if a not in TG]
  if refs:
    for r in refs:
      b,cv=r.rsplit(' ',1);c,v=cv.split(':');a,z=(v.split('-')+[v])[:2]
      for j in range(int(a),int(z)+1):
        t=V[b][int(c)-1][j-1];print(b[:4],c,j,t)
        for k in codes:print('   ',k,conv(t,k))
  else:
    for k in codes:
      o={b:[[conv(v,k) for v in c] for c in V[b]] for b in V}
      json.dump({'v':o,'gaps':[],'merged':[]},open(f'/root/w/out/{k}.json','w'),ensure_ascii=False)
      print(k,sum(len(c) for b in o.values() for c in b),sum(1 for b in o.values() for c in b for v in c if not v))
