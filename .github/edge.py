from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
before,after=["const prm=ready37(cue,{speed:speed*scale,aim:line+sign*(angle+da)*D2R,tipX:0,tipY:0,elev:0,pivotLen:S.pivot},working);","// Perturb the resolved stroke, then apply the same rail clearance as launch.\n    const prm=center?ready37(cue,{...center.prm,speed:center.prm.speed*scale,\n     aim:center.prm.aim+sign*da*D2R},working):\n     ready37(cue,{speed,aim:line+sign*angle*D2R,tipX:0,tipY:0,elev:0,pivotLen:S.pivot},working);"]
assert s.count(before)==1
s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='826b2ede0b8b19730e884020b5765efa24c6104ae4018aed80575106d963afd2'
print("tested",hashlib.sha256(s.encode()).hexdigest())