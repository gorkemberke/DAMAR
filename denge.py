"""Python 3 + Node.js 18. python3 denge.py --gun 60 --paket 4500"""
import argparse, subprocess, json
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--gun',type=int,default=60)
p.add_argument('--paket',type=int,default=4500)
a=p.parse_args()
if not 1<=a.gun<=1000 or a.paket<0: p.error('Parametreler geçersiz')
engine=(Path(__file__).parent/'dist/index.html').read_text().split('<script>')[1].split('</script>')[0]
engine=engine.replace('pack35(i)?4500:0','pack35(i)?'+str(a.paket)+':0')
driver="""
const vm=require('vm'),{engine,days,wrap,scenario}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const c=vm.createContext({days,wrap,document:{getElementById(){return {}},addEventListener(){}},
 setInterval(){},localStorage:{getItem(){},setItem(){}},confirm:()=>true})
vm.runInContext(engine,c)
console.log(JSON.stringify(vm.runInContext(scenario,c)))
"""
scenario="""
let clockSim=1700000000000
Date.now=()=>clockSim
open33=()=>{}
draw=()=>{s.peak33=Math.max(s.peak33,worth33());log35()}
function trial(limitLevel,packs,invest){
 s=fresh();s.opening=s.c;page=0;batch=3;draw()
 let times=[null,null,null]
 for(let day=1;day<=days;day++){
  if(s.l<limitLevel&&s.c>=price()+16000*(s.l+2))action(3)
  if(invest&&s.units33[0]<4&&s.c>capital33(0,s.units33[0]+1)-capital33(0,s.units33[0])+16000*s.l+40000)buy33(0)
  if(s.a>=3&&s.p<6*s.l)chain()
  while(s.p>=6&&s.a){
   let pick=-1,best=-Infinity,use=false
   for(let i=0;i<cities.length;i++){
    let extra=packs&&s.c>=wrap?premiumPrice35(i)-wrap:0
    let value=margin(i)+Math.max(0,extra)
    if(value>best){pick=i;best=value;use=extra>0}
   }
   if(best<=0)break
   premium35=use;send34(pick);if(!s.trip34.length)throw Error('Sevkiyat başlatılamadı')
   clockSim+=40000;finish34()
   if(allowed34(6))missions().forEach(([_,v,target],i)=>{if(v>=target)finance(i+7)})
   levels33.forEach((_,i)=>{if(ready33(i))collect33(i)})
  }
  end()
  if(balance()>=500000&&!times[0])times[0]=day
  if(worth33()>=1000000&&!times[1])times[1]=day
  if(balance()>=500000&&s.t>=120&&s.towns34.length>=5&&s.l>=2&&!times[2])times[2]=day
  if(times.every(Boolean))break
 }
 return times
}
let results=[]
for(let l of [1,2,3])for(let p of [false,true])for(let b of [false,true])results.push([l,p,b,...trial(l,p,b)])
results
"""
data=json.dumps(dict(engine=engine,days=a.gun,wrap=a.paket,scenario=scenario))
rows=json.loads(subprocess.check_output(['node','-e',driver],input=data,text=True))
print('Tesis sınırı | Premium seçeneği | Yatırım | 500 bin net | 1 milyon şirket değeri | Bölgesel hedef')
for level,pack,invest,*times in rows:
    print(level,'evet' if pack else 'hayır','evet' if invest else 'hayır',*(n or '—' for n in times),sep=' | ')
print('81 ilde en yüksek anlık marj. Taşeron, tam üretim, görev ödülleri. Gün sonu ölçümü. — hedefe ulaşılamadı.')
