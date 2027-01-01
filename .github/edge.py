from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
for before,after in [["    // A scoring stroke that picks up an extra rail in the outer probes\n    // warrants one second speed. Verify its whole spread from scratch.\n    if(!x.speedRetry&&samples.length>=6&&score&&safe&&da!==0&&\n       sim.events.some(e=>e.type==='pocket'&&e.id===id&&e.pocketKey===center.pocket)&&\n       sim.events.filter(e=>e.type==='cushion'&&e.id===id&&e.feature==='cushion').length>1){\n     list.splice(list.indexOf(x)+1,0,{...x,speedRetry:true,t:{...t,prm:{...t.prm,speed:3.9}},offset:0});\n    }\n","    // After both speeds graze another rail, trim the aim away from that edge once.\n    // Each retry must pass the entire accuracy spread on its own.\n    if(!x.trimRetry&&samples.length>=6&&score&&safe&&da!==0&&\n       sim.events.some(e=>e.type==='pocket'&&e.id===id&&e.pocketKey===center.pocket)&&\n       sim.events.filter(e=>e.type==='cushion'&&e.id===id&&e.feature==='cushion').length>1){\n     const retry=x.speedRetry?{...x,trimRetry:true,offset:-da*.05}\n      :{...x,speedRetry:true,t:{...t,prm:{...t.prm,speed:3.9}},offset:0};\n     list.splice(list.indexOf(x)+1,0,retry);\n    }\n"],["flatRead?(x.speedRetry?'別の強さも試し、':'')","flatRead?(x.trimRetry?'余分なクッションを避けるため、強さを変えて狙いも微調整し、':x.speedRetry?'別の強さも試し、':'')"],["if(hillWinSearch&&phase.halfNeeded===1&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&","if(hillWinSearch&&(phase.halfNeeded===1||phase.clinchNeeded===1)&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='513b5a94227476e8bef3066a53663fa476cf235d04a0fdb7bc53d38214afbd1a'
print("tested",hashlib.sha256(s.encode()).hexdigest())