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
for before,after in [["// Locked eight at the long rail. Only after ordinary recovery has failed,\n// compare thin direct contacts with the actual elevated cue. A legal exit\n// need not be a safe leave. Keep these two measurements separate.\nif(!pick&&!returnEscape&&cue&&!placement&&alive()&&MATCH.fujiyamaRule==='osaka'&&","// A single legal center hit can still miss or die before the rail.\n// Compare the thin escape only after ordinary recovery failed or proved fragile.\nif((!pick||(!pick.rails&&!pick.contactTrials&&!pick.out.continuation))&&\n !returnEscape&&cue&&!placement&&alive()&&MATCH.fujiyamaRule==='osaka'&&"],["  cuts392:for(const [angle,speed]","  const fallback=pick;\n  if(fallback){\n   const p=fallback.prm;\n   let fouls=0,complete=true;\n   for(const [da,scale] of grid){\n    if(!alive())return [];\n    if(performance.now()>end-40){complete=false;break;}\n    const q={...p,aim:p.aim+da*D2R,speed:p.speed*scale};\n    const sim=await fujiyamaOpeningShotPromise(working,q,[fallback.first],token,null,end,true,.25);\n    if(!alive())return [];\n    if(!sim?.stopped){complete=false;break;}\n    const o=fujiyamaShotOutcome(working,sim,turn,legalIds);\n    if(!da&&scale===1&&(o.first!==fallback.first||o.foul||o.adverse)){complete=false;break;}\n    if(o.foul)fouls++;\n   }\n   if(complete&&fouls*2>grid.length){\n    liveTrace.railFallbackFouls=fouls;\n    pick=null;\n   }\n  }\n  if(!pick){\n  cuts392:for(const [angle,speed]"],["   if(!exposed)break cuts392;\n  }\n }","   if(!exposed)break cuts392;\n  }\n  if(!pick)pick=fallback;\n  }\n }"],[" r.lockedRail392=pick.lockedRail392;\n r.selectionReason=pick.first+"," r.lockedRail392=pick.lockedRail392;\n const warning=liveTrace.railFallbackFouls?'最初の守備は誤差9条件中'+liveTrace.railFallbackFouls+'条件でファウルになるため、':'';\n r.selectionReason=warning+pick.first+"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
assert hashlib.sha256(s.encode()).hexdigest()=='ee36a5b127bc61e2d67b2ece226073e19436e36eee0a38e541b7f0ae48128b35'
Path('control.html').write_bytes(s.encode())
for before,after in [["cuts392:for(const [angle,speed] of [[51.5,2.1],[48,2.5],[44,1.6]])for(const b of near)for(const side of [1,-1]){","// Compare a slightly fuller, firmer hit if most thin leaves still offer a reply.\n  const refine=[49.56,2.24];\n  cuts392:for(const lane of [[51.5,2.1],refine,[48,2.5],[44,1.6]])for(const b of near)for(const side of [1,-1]){\n   if(lane===refine&&!(pick?.lockedRail392?.exposed>=5))continue;\n   const [angle,speed]=lane;"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='b1e55e17d47734b4d3bd83ccbf78f2988967af2fbcc833927f9e1c563da86e0c'
print('tested',hashlib.sha256(s.encode()).hexdigest())
