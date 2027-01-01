from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
for before,after in [["if(hillWinSearch&&phase.halfNeeded===1&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&","if(hillWinSearch&&(phase.halfNeeded===1||phase.clinchNeeded===1)&&MATCH.raceTo===2&&MATCH.fujiyamaHalf===2&&"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='d32eaa619bbc12d643dad71c37b3b97a250d6acd91481e72a32d47e6ea6986df'
print("tested",hashlib.sha256(s.encode()).hexdigest())