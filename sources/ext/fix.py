def fix(B):
  def sp(t,*ms):
    o=[]
    for m in ms:
      i=t.index(m);o.append(t[:i].strip());t=t[i:]
    return o+[t.strip()]
  for b,c,m in(('Numbers',13,'También vimos allí'),('Numbers',30,'Estas son las ordenanzas'),('1 Samuel',24,'Entonces David juró'),('Hosea',12,'Enojado ha Ephraim'),('Jonah',2,'Y mandó Jehová al pez')):
    C=B[b][c-1];B[b][c-2][-1]=C[0];B[b][c-1]=C[1:-1]+sp(C[-1],m)
  def two(b,c,v,m,cap=True):
    C=B[b][c-1];x,y=sp(C[v-1],m);C[v-1]=x;C.insert(v,y[0].upper()+y[1:]);assert C.pop()=='',(b,c)
  two('2 Samuel',20,25,'é Ira Jaireo');two('2 Chronicles',33,24,'y el pueblo de la tierra puso');two('Job',35,15,'por eso Job');two('Acts',19,40,'Y habiendo dicho esto');two('2 Corinthians',13,12,'Todos los santos')
  J=B['Job'];c38,c39,c40=J[37],J[38],J[39]
  c38[38:41]=c39[:3]
  t=sp(c39[29],'Ella habita','Desde allí','Sus pollos')
  i=t[3].index('ella.')+5 if 'ella.' in t[3] else None
  rest=t[3]
  a=sp(rest,'A más de eso respondió')
  J[38]=c39[3:29]+t[:3]+[a[0]]
  import re
  tail=a[1]
  q=sp(tail,'¿Es sabiduría','Y respondió Job','He aquí que yo soy vil','Una vez hablé')
  J[39]=q+c40[:19]
  L=list(B)
  for b in L[L.index('Romans'):L.index('James')]:
    t=B[b][-1][-1];i=t.rindex('Amén.');B[b][-1][-1]=t[:i+5]
