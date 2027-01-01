from pathlib import Path
import hashlib
src=Path('REAL_POOL_SIMULATOR_0.3.394-preview.html').read_bytes()
assert hashlib.sha256(src).hexdigest()=='b57fd696df4f287c525383e03c28337cc79ed8a67daa50297dfb7133ffcbf7d8'
s=src.decode()
Path('baseline.html').write_bytes(src)
print("tested",hashlib.sha256(src).hexdigest())
for before,after in [[" for(const [cut,speed,tipY] of [[0,3.3,-.25],[-.12,3,-.32],[.12,3.6,-.2]]){"," // Preserve the original strokes. Vary one input at a time before\n // coupling a thin cut with a small increase in pace.\n const strokes=[\n  [0,3.3,-.25],[-.12,3,-.32],[.12,3.6,-.2],\n  [-.035,3.3,-.25],[.035,3.3,-.25],[-.07,3.3,-.25],[.07,3.3,-.25],\n  [0,3.25,-.25],[0,3.35,-.25],[0,3.4,-.25],[0,3.45,-.25],\n  [0,3.3,-.26],[0,3.3,-.24]\n ];\n const refine=[[-.035,3.35,-.25],[-.035,3.325,-.25],[.035,3.35,-.25],[.035,3.325,-.25]];\n for(const [cut,speed,tipY] of strokes.concat(refine)){\n  // No stable first shot means there is no reason to spend the\n  // remaining defensive search budget on fine adjustments.\n  if(t.attempts.length===strokes.length&&!t.attempts.some(x=>x.keep===grid.length))break;"]]:
 assert s.count(before)==1
 s=s.replace(before,after)
Path('candidate.html').write_bytes(s.encode())
assert hashlib.sha256(s.encode()).hexdigest()=='e7a8de0a77a76321bf4536c46f51d22bdad28a26c5c37dced54c95ce17dd084d'
print("tested",hashlib.sha256(s.encode()).hexdigest())