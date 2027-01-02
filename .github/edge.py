from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
for before,after in [["if(hillWinSearch&&phase.halfNeeded===1&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&","if(hillWinSearch&&(phase.halfNeeded===1||phase.clinchNeeded===1)&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&"],["if(!x.speedRetry&&samples.length>=6&&score&&safe&&da!==0&&\n       sim.events.some(e=>e.type==='pocket'&&e.id===id&&e.pocketKey===center.pocket)&&\n       sim.events.filter(e=>e.type==='cushion'&&e.id===id&&e.feature==='cushion').length>1){\n     list.splice(list.indexOf(x)+1,0,{...x,speedRetry:true,t:{...t,prm:{...t.prm,speed:3.9}},offset:0});","if((!x.speedRetry||(!x.finalRetry&&phase.clinchNeeded===1&&phase.halfNeeded>1))&&samples.length>=6&&score&&safe&&da!==0&&\n       sim.events.some(e=>e.type==='pocket'&&e.id===id&&e.pocketKey===center.pocket)&&\n       sim.events.filter(e=>e.type==='cushion'&&e.id===id&&e.feature==='cushion').length>1){\n     // After the second speed fails on an outer angle, re-test the full grid for each alternative.\n     const options=x.speedRetry?[[4,0],[3.9,-.04],[3.9,.04],[4.1,0]]:[[3.9,0]];\n     list.splice(list.indexOf(x)+1,0,...options.map(([speed,offset])=>({...x,speedRetry:true,finalRetry:!!x.speedRetry,t:{...t,prm:{...t.prm,speed}},offset})));"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='62168b9e083515f2d37149165f626d57d2878dfdbcc3d44b793e58684715b055'
print("tested",hashlib.sha256(s.encode()).hexdigest())