import json,sys
K=[(0,(30,24,185),(11,29,0),1.5,0,0),(.18,(17,19,122),(11,28,0),1.4,0,0),(.34,(6,11,66),(10,27,0),1.18,0,0),(.46,(1,15,28),(4,24,-20),1.05,0,0),(.54,(0,18,7),(0,22,-60),1.0,.03,.03),(.61,(0,17,-14),(0,23,-90),1.0,.14,.06),(.74,(0,14,-38),(1,24,-140),1.02,.72,.12),(.87,(0,30,-52),(4,34,-190),1.06,1,.25),(1,(0,64,-16),(9,54,-230),1.15,1,.42)]
def lerp(a,b,f): return tuple(x+(y-x)*f for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*f
def cr(p0,p1,p2,p3,t0,t1,t2,t3,t):
  def one(a,b,c,d):
    m1=(c-a)/(t2-t0) if t2!=t0 else 0; m2=(d-b)/(t3-t1) if t3!=t1 else 0; H=t2-t1; s=(t-t1)/H
    return (2*s**3-3*s*s+1)*b+(s**3-2*s*s+s)*H*m1+(-2*s**3+3*s*s)*c+(s**3-s*s)*H*m2
  return [one(*q) for q in zip(p0,p1,p2,p3)] if isinstance(p0,tuple) else one(p0,p1,p2,p3)
def cam(t):
  i=max(j for j in range(len(K)-1) if K[j][0]<=t); k=[K[max(0,i-1)],K[i],K[i+1],K[min(len(K)-1,i+2)]]; ts=[x[0] for x in k]
  o=[cr(*[x[j] for x in k],*ts,t) for j in range(1,6)]
  return dict(ro=o[0],ta=o[1],fov=o[2],G=max(0,min(1,o[3])),DAY=max(0,o[4]),T=t*6)
def film(n): return [dict(cam(i/(n-1)),name=f'f{i:03}') for i in range(n)]
P=dict(islands=dict(ro=(-14,47,34),ta=(-66,50,-70),fov=1.5,G=1,DAY=0),street=dict(ro=(-3,5,-60),ta=(5,16,-150),fov=1.0,G=1,DAY=.1),road=dict(ro=(14,20,112),ta=(-4,3,48),fov=1.2,G=0,DAY=.1),planet=dict(ro=(0,60,60),ta=(52,150,-260),fov=1.9,G=0,DAY=0),gate=dict(ro=(-26,9,44),ta=(12,24,-6),fov=1.0,G=0,DAY=.0),valley=dict(ro=(70,62,120),ta=(-20,8,-40),fov=1.3,G=1,DAY=.35),dawn=dict(ro=(34,30,175),ta=(12,26,0),fov=1.6,G=1,DAY=.7))
if __name__=='__main__':
  n=int(sys.argv[1]); json.dump(film(n),open(sys.argv[2]+'/film.json','w')); json.dump([dict(v,name='p_'+k) for k,v in P.items()],open(sys.argv[2]+'/plates.json','w'))
