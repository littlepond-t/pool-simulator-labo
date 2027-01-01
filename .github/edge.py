from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
for before,after in [["[[0,3.3,-.25],[-.12,3,-.32],[.12,3.6,-.2]]","[[0,3.3,-.25],[-.12,3,-.32],[.12,3.6,-.2],[-.035,3.3,-.25],[.035,3.3,-.25],[-.07,3.3,-.25],[.07,3.3,-.25],[0,3.25,-.25],[0,3.35,-.25],[0,3.4,-.25],[0,3.45,-.25],[0,3.3,-.26],[0,3.3,-.24],[-.035,3.35,-.25],[-.035,3.325,-.25]]"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='486f428c7db73f7c5994f19a5228de4916eb78a3ddd9fa3cfdaeb033698da82c'
print("tested",hashlib.sha256(s.encode()).hexdigest())
from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
for before,after in [["[[0,3.3,-.25],[-.12,3,-.32],[.12,3.6,-.2]]","[[0,3.3,-.25],[-.12,3,-.32],[.12,3.6,-.2],[-.035,3.3,-.25],[.035,3.3,-.25],[-.07,3.3,-.25],[.07,3.3,-.25],[0,3.25,-.25],[0,3.35,-.25],[0,3.4,-.25],[0,3.45,-.25],[0,3.3,-.26],[0,3.3,-.24]]"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('ak.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='4d9ce695a9887df4f7de90ce7f2a619fe330d69983480bf3332dcede43fccc0c'
print("tested",hashlib.sha256(s.encode()).hexdigest())