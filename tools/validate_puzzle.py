#!/usr/bin/env python3
"""Validate crossword dimensions, clue placement, numbering and connectivity."""
import argparse,json
from pathlib import Path
def validate(p):
 e=[]; grid=p.get("grid",{}); R=grid.get("rows"); C=grid.get("cols"); cells=grid.get("cells"); sol=p.get("solution"); entries=p.get("entries",[])
 if not isinstance(R,int) or not isinstance(C,int) or R<1 or C<1:return ["invalid grid dimensions"]
 if not isinstance(cells,list) or len(cells)!=R or any(not isinstance(x,list) or len(x)!=C for x in cells):return ["playable grid dimensions mismatch"]
 if not isinstance(sol,list) or len(sol)!=R or any(not isinstance(x,str) or len(x)!=C for x in sol):return ["solution dimensions mismatch"]
 if len(entries)<6:e.append(f"only {len(entries)} entries; minimum is 6")
 answers=[x.get("answer") for x in entries]
 if len(set(answers))!=len(answers):e.append("duplicate answers")
 cover={}; starts={}
 for x in entries:
  w=x.get("answer",""); d=x.get("direction"); r=x.get("row"); c=x.get("col"); n=x.get("number")
  if d not in ("across","down") or not isinstance(r,int) or not isinstance(c,int):e.append(f"invalid entry coordinates: {w}");continue
  if not w or not x.get("clue") or not x.get("source_urls"):e.append(f"missing answer/clue/source: {w}");continue
  dr,dc=(0,1) if d=="across" else (1,0)
  for i,ch in enumerate(w):
   rr,cc=r+dr*i,c+dc*i
   if not(0<=rr<R and 0<=cc<C):e.append(f"{w} outside grid");break
   if sol[rr][cc]!=ch:e.append(f"{w} mismatch at {rr},{cc}")
   cover.setdefault((rr,cc),[]).append(w)
  starts[(r,c,d)]=n
 for r in range(R):
  for c in range(C):
   ch=sol[r][c]; cell=cells[r][c]
   if ch=="#":
    if cell is not None:e.append(f"black cell mismatch at {r},{c}")
   elif not ch.isalpha() or cell is None:e.append(f"letter/playable cell mismatch at {r},{c}")
   if ch!="#" and (r,c) not in cover:e.append(f"uncovered letter at {r},{c}")
 expected={}; n=0
 for r in range(R):
  for c in range(C):
   if sol[r][c]=="#":continue
   a=(c==0 or sol[r][c-1]=="#") and c+1<C and sol[r][c+1]!="#"
   d=(r==0 or sol[r-1][c]=="#") and r+1<R and sol[r+1][c]!="#"
   if a or d:n+=1;expected[(r,c)]=n
 for (r,c,d),num in starts.items():
  if expected.get((r,c))!=num:e.append(f"wrong clue number at {r},{c}: {num}, expected {expected.get((r,c))}")
 graph={w:set() for w in answers}
 for sharing in cover.values():
  for w in sharing:graph[w].update(z for z in sharing if z!=w)
 if answers:
  seen=set(); stack=[answers[0]]
  while stack:
   w=stack.pop()
   if w not in seen:seen.add(w);stack.extend(graph.get(w,set())-seen)
  if len(seen)!=len(answers):e.append("entries are not connected through crossings")
 return e
def main():
 a=argparse.ArgumentParser();a.add_argument("puzzle");a.add_argument("--expect",choices=("easy","medium","expert"));x=a.parse_args()
 p=json.loads(Path(x.puzzle).read_text(encoding="utf-8"));errors=validate(p)
 if x.expect:
  dims={"easy":(5,7),"medium":(11,11),"expert":(11,11)}[x.expect]
  if (p["grid"]["rows"],p["grid"]["cols"])!=dims:errors.append(f"{x.expect} must be {dims[0]}x{dims[1]}")
  if p.get("difficulty")!=x.expect:errors.append(f"difficulty label must be {x.expect}")
 if errors:
  print(f"FAILED: {len(errors)} issue(s)");[print("- "+z) for z in errors];raise SystemExit(1)
 print(f"PASS: {x.puzzle} — {len(p['entries'])} entries, {p['grid']['rows']}x{p['grid']['cols']}")
if __name__=="__main__":main()
