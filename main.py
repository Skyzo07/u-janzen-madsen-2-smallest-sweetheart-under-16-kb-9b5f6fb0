import json,os,re
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(I)[0]
a,b,c,e=json.load(open(I+'/'+i)).values()
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
S=lambda s:{w.lower()for w in W(s)if w[2:]}
r=[]
for l in[h[6:]for h in c if h[0]in'u']:
 if S(l)&S(e):r+=N(l)
w='yay hug nap safe vent hype alone game'.split()['hapsadtiranxangexclonbor'.find(b[:3])//3]
p='hey '+a+', '+w+'! '+' '.join(r)
json.dump({'reply':p,'remember':N(e)and[' '.join(N(e))]or[]},open(O+'/'+i[:-2]+'out','w'))
