# log-space trend scan
from os import*
from math import*
from io import*
I,O=[getenv('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')];f=listdir(I)[0]
t,y=eval(open(I+'/'+f).read()).values();y=[*map(log10,y)];n=len(y);m=sorted(y)[n//2]
t,y=zip(*[(a,b)for a,b in zip(t,y)if b>m-.45]);n=len(y)
r=[sorted(y[i:i+5])[2]for i in range(n-4)];a=sorted(r[:n//3])[n//6];e=sorted(r[-n//6:])[n//12];q=max(r[n//6:])
l='no_change'if n>14 and t[-1]-t[0]>14 else'insufficient_data'
if q-a>.07 and l[0]=='n':
 k=e-a<.62*(q-a)and q-e>.07;v=a+(.5*(q-a)if k else max(.06,.1*(q-a)))
 j=next((j for j in range(n-13)if t[j]>t[0]+6 and r[j]>v and r[j+3]>v),n-13);o=t[j+2]
 l='spike_recovery'if k else'sustained_rise'if e-r[j+4]>max(.07,.25*(e-a))else'step_stable'
open(O+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%(l,o if l[0]=='s'else'null'))
