import json,re,sys
d=json.load(open('/root/w/es/SpaRV.json'))
KJ=json.load(open('/root/w/x-bibles-now/fa.json'))['v'];names=list(KJ)
B={n:[[v['text'] for v in c['verses']] for c in b['chapters']] for n,b in zip(names,d['books'])}
for n in names:assert [len(c) for c in B[n]]==[len(c) for c in KJ[n]],n
from fix import fix
fix(B)
for n in names:assert [len(c) for c in B[n]]==[len(c) for c in KJ[n]],(n,[(i+1,len(x),len(y)) for i,(x,y) in enumerate(zip(B[n],KJ[n])) if len(x)!=len(y)])
LET='A-Za-zÁÉÍÓÚÜÑáéíóúüñ'
low=set()
for b in B.values():
  for c in b:
    for v in c:low.update(re.findall('(?<!['+LET+'])[a-záéíóúüñ]+',v))
LX=dict(x.split('=') for x in '''y=i|e=i|á=a|é=i|ó=o|ú=u|no=nu|muy=mu|para=pa|todo=tou|toda=toa|todos=tous|todas=toas|nada=ná|así=asina|ahora=agora|también=tamién|tampoco=tampocu|donde=andi|dónde=ándi|adonde=andi|nadie=naidi|aunque=anque|hoy=oi|voy=voi|soy=soi|doy=doi|estoy=estoi|rey=rei|ley=lei|buey=buei|hay=ai|nosotros=mosotrus|nosotras=mosotras|vosotros=vusotrus|vosotras=vusotras|nos=mos|os=vus|nuestro=muestru|nuestra=muestra|nuestros=muestrus|nuestras=muestras|vuestro=vuestru|vuestros=vuestrus|se=se|le=le|les=les|lo=lo|los=los|me=me|te=te|de=de|que=que|qué=qué|si=si|con=con|por=pol|porque=polque|en=en|sin=sin|él=él|yo=yo|como=comu|cómo=cómu|cual=cual|cuál=cuál|mas=peru|empero=peru|sino=sinu|pero=peru|vida=via|vidas=vias|cada=ca|después=endispués|entonces=entoncis|mientras=mentris|mismo=mesmu|misma=mesma|mismos=mesmus|mismas=mesmas|mujer=mujel|mujeres=mujeris|madre=madri|padre=padri|pared=paré|sed=sé|mucho=muchu|muchos=muchus|ciudad=ciudá|ciudades=ciudais|noche=nochi|alguno=argunu|algún=argún|asimismo=asinamesmu|cabeza=cabeça|corazón=coraçón|vez=vez|veces=vezis|varón=ombri|varones=ombris|hombre=ombri|hombres=ombris|hambre=hambri|cuchillo=cuchillu|puerco=cochinu|puercos=cochinus|criatura=criatura|niño=muchachinu|niños=muchachinus|bajo=baju|huerto=huertu|dentro=drentu|adentro=adrentu|pobre=probi|pobres=probis|sangre=sangri|nombre=nombri|nombres=nombris|lumbre=lumbri|agua=agua|cerca=cerca|dios=dios|dioses=diosis|fe=fe|fin=fin|fiel=fiel|faz=cara|fama=fama|familia=familia|familias=familias|vos=vos|dos=dos|tres=tres|pues=pos|es=es|mes=mes|sean=sean|grande=grandi|gran=gran|pequeño=chicu|pequeños=chicus|pequeña=chica|pequeñas=chicas|mozo=moçu|moza=moça|marido=maríu|cabra=cabra|sábado=sábadu|sábados=sábadus|hígado=hígadu|dado=dau|dada=dá|estado=estau|solo=solu|sólo=sólu|antes=enantis|delante=elanti|detrás=etrás|debajo=embaju|encima=encima|desde=dendi|hacia=pa|hasta=hata|siempre=siempri|luego=luegu|algo=argu|mayor=mayol|menor=menol|mejor=mejol|peor=peol|ti=ti|mí=mí|vid=vi|lid=li|ido=íu|usted=usté|entre=entri|sobre=sobri|contra=contra|afuera=ahuera|ay=ai|oh=oh|o=o|u=u|sí=sí|ha=á|he=é|has=as|han=án|hemos=emus|habéis=eis|hé=é|haber=avel|había=avía|habían=avían|habías=avías|hubo=uvu|hubiere=uviera|hubiera=uviera|habrá=abrá|habrán=abrán|haya=aya|hayan=ayan|hayas=ayas|habiendo=aviendu|habido=avíu|uno=unu|unos=unus|ninguno=dengunu|ninguna=denguna|ningún=dengún|varios=varius'''.split('|') if '=' in x)
VW='aeiouáéíóúü'
def plain(w):
  if w in LX:return LX[w]
  a=w
  # archaic accents
  if re.fullmatch('(fu|di|vi)[éóí]',w):a=w.replace('é','e').replace('ó','o').replace('í','i')
  a=re.sub('^habl','palr',a)
  a=re.sub('^(fu)(?=[eé])','hu',a);a=re.sub('^(a|re|es)fu(?=e)',r'\1hu',a)
  a=re.sub('^ex(?=[^'+VW+'h])','es',a);a=a.replace('xc','c').replace('xt','st')
  a=a.replace('gn','n');a=re.sub('cc(?=i)','c',a);a=re.sub('(?<=[aeou])ct','t',a);a=re.sub('(?<=[aeiou])pt','t',a)
  a=re.sub('^obs','os',a);a=re.sub('^(tra|i|co)ns(?=[tcp])',r'\1s',a)
  a=re.sub('([pbcfg])l(?=['+VW+'])',r'\1r',a)
  # participles, before final vowels
  acc=re.search('[áéíóú]',a)
  m=re.search('(ad|id|íd)([oa])(s?)$',a)
  if m and len(a)>4 and not(acc and m[1]!='íd'):
    st=a[:m.start()];s=m[3]
    if m[1]=='ad':a=st+('au'+s if m[2]=='o' else 'á'+s)
    else:a=st+('íu'+s if m[2]=='o' else 'ía'+s)
    if st and st[-1] in 'aeo' and m[1]=='ad':pass
  elif re.search('[aeií]d$',a) and len(a)>3 and not re.search('uésped$',a):
    a=a[:-2]+{'a':'á','e':'é','i':'í','í':'í'}[a[-2]]
  elif a.endswith('ud') and len(a)>3:a=a[:-2]+'ú'
  elif a.endswith('dades'):a=a[:-5]+'dais'
  elif a.endswith('tades'):a=a[:-5]+'tais'
  elif len(re.findall('[aeiouáéíóú]+',a))>1 or re.search('[íú][oe]s?$',a):
    a=re.sub('(?<!^)o(s?)$',r'u\1',a);a=re.sub('(?<!^)e(s?)$',r'i\1',a)
    a=re.sub('(?<=['+VW+'bcdfghjlmnñpqrstvxyz])en$','in',a);a=re.sub('on$','un',a)
  a=re.sub('uu(s?)$',r'uu\1',a).replace('quu','cu')
  a=re.sub('gui$','gui',a)
  # liquids
  a=re.sub('(?<=[aeiouáéíóú])r(l[aeiou]s?|l[iu]s?)$',r'\1',a)
  mm=re.search('(se|me|te|nos|os)$',w)
  if mm and w[:-len(mm[1])] in low and w[:-len(mm[1])][-2:] in('ar','er','ir'):a=re.sub('r(?=(se|si|me|mi|te|ti|nos|nus|os|us)$)','l',a)
  a=re.sub('r$','l',a) if len(a)>2 else a
  a=re.sub('(?<=['+VW+'])l(?=[tcmpvgzfbdqns])','r',a) if not re.search('l(se|si|me|mi|te|ti|nos)$',a) else a
  a=re.sub('y$','i',a)
  return a
cache={}
def word(m):
  w=m[0]
  if w in cache:return cache[w]
  l=w.lower()
  if w[0].isupper() and not w.isupper() and l not in low and l not in LX or w in('Señor','Dios'):r={'Señor':'Señol'}.get(w,w)
  elif w.isupper() and len(w)>1:
    r=plain(l) if l in low or l in LX else w.capitalize();
    if w=='JEHOVÁ':r='Jehová'
    if not (l in low or l in LX):pass
  elif w[0].isupper():r=plain(l);r=r[0].upper()+r[1:]
  else:r=plain(w)
  cache[w]=r;return r
def conv(v,first=False):
  v=re.sub('^([A-ZÁÉÍÓÚÑ])([A-ZÁÉÍÓÚÑ]+)(?=[ ,])',lambda m:m[1]+m[2].lower(),v)
  s=re.sub('['+LET+']+',word,v)
  s=re.sub(r'\bpa el\b','pal',s);s=re.sub(r'\bpol el\b','pol el',s)
  s=re.sub(r'\ba el\b','al',s);s=re.sub(r'\bde el\b','del',s)
  return re.sub(' +',' ',s).strip()
if __name__=='__main__':
  if len(sys.argv)>1:
    for r in sys.argv[1:]:
      b,cv=r.rsplit(' ',1);c,v=cv.split(':');a,z=(v.split('-')+[v])[:2]
      for j in range(int(a),int(z)+1):print(b[:4],c,j,conv(B[b][int(c)-1][j-1]))
  else:
    o={b:[[conv(v) for v in c] for c in B[b]] for b in B}
    json.dump({'v':o,'gaps':[],'merged':[]},open('/root/w/out/ext.json','w'),ensure_ascii=False)
    print('ext',sum(len(c) for b in o.values() for c in b),sum(1 for b in o.values() for c in b for v in c if not v))
