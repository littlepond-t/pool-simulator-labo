from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
for before,after in [["    // A scoring stroke that picks up an extra rail in the outer probes\n    // warrants one second speed. Verify its whole spread from scratch.\n    if(!x.speedRetry&&samples.length>=6&&score&&safe&&da!==0&&\n       sim.events.some(e=>e.type==='pocket'&&e.id===id&&e.pocketKey===center.pocket)&&\n       sim.events.filter(e=>e.type==='cushion'&&e.id===id&&e.feature==='cushion').length>1){\n     list.splice(list.indexOf(x)+1,0,{...x,speedRetry:true,t:{...t,prm:{...t.prm,speed:3.9}},offset:0});\n    }\n","    // After both speeds graze another rail, trim the aim away from that edge once.\n    // Each retry must pass the entire accuracy spread on its own.\n    if(!x.finalPace&&samples.length>=6&&score&&safe&&da!==0&&\n       sim.events.some(e=>e.type==='pocket'&&e.id===id&&e.pocketKey===center.pocket)&&\n       sim.events.filter(e=>e.type==='cushion'&&e.id===id&&e.feature==='cushion').length>1){\n     const retry=x.trimRetry?{...x,finalPace:true,t:{...t,prm:{...t.prm,speed:4.0}},offset:0}\n      :x.speedRetry?{...x,trimRetry:true,offset:-da*.05}\n      :{...x,speedRetry:true,t:{...t,prm:{...t.prm,speed:3.9}},offset:0};\n     list.splice(list.indexOf(x)+1,0,retry);\n    }\n"],["flatRead?(x.speedRetry?'別の強さも試し、':'')","flatRead?(x.finalPace?'微調整でも余分なクッションに触れたため、元の狙いで少し強くし、':x.trimRetry?'余分なクッションを避けるため、強さを変えて狙いも微調整し、':x.speedRetry?'別の強さも試し、':'')"]]:
    assert s.count(before)==1
    s=s.replace(before,after)
Path("candidate.html").write_bytes(s.encode())
print("candidate",hashlib.sha256(s.encode()).hexdigest())

assert hashlib.sha256(s.encode()).hexdigest()=='2d49775621dd1db42f10266591d385230953b58a694f5fa1edeb88ae883252b5'
Path('previous.html').write_bytes(s.encode())
assert s.count("if(hillWinSearch&&phase.halfNeeded===1&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&")==1
s=s.replace("if(hillWinSearch&&phase.halfNeeded===1&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&","if(hillWinSearch&&(phase.halfNeeded===1||phase.clinchNeeded===1)&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&")
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='e04631b99b644550cc35d5732a424e6e897b56c33ddb894262ae701b009903fe'
print('tested',hashlib.sha256(s.encode()).hexdigest())
