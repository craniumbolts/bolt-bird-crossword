#!/usr/bin/env python3
"""Difficulty-aware deterministic Bolt Bird Crossword generator."""
import argparse,json,random,re
from pathlib import Path
SIZES={"easy":(5,7),"medium":(11,11),"expert":(11,11)}
def norm(s): return re.sub(r"[^A-Z]","",str(s).upper())
def load(paths,level):
 out=[]; seen=set()
 for path in paths:
  data=json.loads(Path(path).read_text(encoding="utf-8")); records=data if isinstance(data,list) else data.get("records",[])
  for x in records:
   a=norm(x.get("answer",""))
   if x.get("verified") is True and x.get("editorial_status")=="approved" and x.get("clue") and x.get("source_urls") and str(x.get("difficulty","")).lower()==level and 3<=len(a)<=11 and a not in seen:
    seen.add(a); out.append({**x,"answer":a})
 return out
def can(g,w,r,c,d):
 R,C=len(g),len(g[0]); dr,dc=(0,1) if d=="across" else (1,0); er,ec=r+dr*(len(w)-1),c+dc*(len(w)-1)
 if r<0 or c<0 or er>=R or ec>=C:return False
 br,bc=r-dr,c-dc; ar,ac=er+dr,ec+dc
 if 0<=br<R and 0<=bc<C and g[br][bc]:return False
 if 0<=ar<R and 0<=ac<C and g[ar][ac]:return False
 cross=0
 for i,ch in enumerate(w):
  rr,cc=r+dr*i,c+dc*i; old=g[rr][cc]
  if old and old!=ch:return False
  if old==ch:cross+=1
  else:
   sides=((rr-1,cc),(rr+1,cc)) if d=="across" else ((rr,cc-1),(rr,cc+1))
   if any(0<=sr<R and 0<=sc<C and g[sr][sc] for sr,sc in sides):return False
 return cross>0 or not any(ch for row in g for ch in row)
def put(g,w,r,c,d):
 dr,dc=(0,1) if d=="across" else (1,0)
 for i,ch in enumerate(w):g[r+dr*i][c+dc*i]=ch
def placements(g,w):
 R,C=len(g),len(g[0]); out=set()
 for d in ("across","down"):
  dr,dc=(0,1) if d=="across" else (1,0)
  for i,ch in enumerate(w):
   for rr in range(R):
    for cc in range(C):
     if g[rr][cc]==ch:
      r,c=rr-dr*i,cc-dc*i
      if (r,c,d) not in out and can(g,w,r,c,d):out.add((r,c,d))
 return list(out)
def build(items,R,C,limit,seed):
 rng=random.Random(seed)
 starters=items[:]
 rng.shuffle(starters)
 nodes=0
 budget=250000

 def search(g,chosen,left):
  nonlocal nodes
  nodes+=1
  if len(chosen)>=limit:
   return g,chosen
  if len(chosen)>=min(6,limit) and nodes>budget//2:
   return g,chosen
  if nodes>budget:
   return (g,chosen) if len(chosen)>=min(6,limit) else None

  options=[]
  for x in left:
   ps=placements(g,x["answer"])
   for r,c,d in ps:
    dr,dc=(0,1) if d=="across" else (1,0)
    crosses=sum(1 for i,ch in enumerate(x["answer"]) if g[r+dr*i][c+dc*i]==ch)
    options.append((x,r,c,d,crosses))
  rng.shuffle(options)
  # Prefer placements that create multiple crossings; retain randomized tie-breaking.
  options.sort(key=lambda z:z[4],reverse=True)
  for x,r,c,d,_ in options:
   ng=[row[:] for row in g]
   put(ng,x["answer"],r,c,d)
   result=search(ng,chosen+[{"item":x,"row":r,"col":c,"direction":d}],
                 [z for z in left if z["answer"]!=x["answer"]])
   if result and len(result[1])>=min(6,limit):
    return result
  return (g,chosen) if len(chosen)>=min(6,limit) else None

 for first in starters:
  w=first["answer"]
  for d in rng.sample(["across","down"],2):
   if len(w)>(C if d=="across" else R):
    continue
   g=[[""]*C for _ in range(R)]
   r=(R-1)//2 if d=="across" else (R-len(w))//2
   c=(C-len(w))//2 if d=="across" else (C-1)//2
   put(g,w,r,c,d)
   result=search(g,[{"item":first,"row":r,"col":c,"direction":d}],
                 [x for x in items if x["answer"]!=w])
   if result and len(result[1])>=min(6,limit):
    return result
 raise RuntimeError(f"Unable to create a connected {R}x{C} grid from {len(items)} approved clues after {nodes} placement attempts; add more varied approved answers.")
def serialize(g,chosen,date,level):
 # Preserve the requested full grid dimensions; do not crop unused edge cells.
 starts={}
 for p in chosen: starts[(p["row"],p["col"],p["direction"])]=p
 nums={}; n=0
 for r in range(len(g)):
  for c in range(len(g[0])):
   if not g[r][c]:continue
   a=(c==0 or not g[r][c-1]) and c+1<len(g[0]) and bool(g[r][c+1])
   d=(r==0 or not g[r-1][c]) and r+1<len(g) and bool(g[r+1][c])
   if a or d:n+=1; nums[(r,c)]=n
 entries=[]
 for (r,c,d),p in starts.items():
  x=p["item"]; entries.append({"number":nums[(r,c)],"direction":d,"row":r,"col":c,"answer":x["answer"],"clue":x["clue"],"display_answer":x.get("display_answer",x["answer"]),"source_urls":x["source_urls"]})
 sol=["".join(ch or "#" for ch in row) for row in g]
 return {"id":f"bolt-{date}-{level}","date":date,"title":"Bolt Bird Crossword","edition":"Mini","difficulty":level,"grid":{"rows":len(g),"cols":len(g[0]),"cells":[["" if ch else None for ch in row] for row in g]},"entries":sorted(entries,key=lambda e:(e["number"],e["direction"])),"solution":sol,"status":"generated_review_required"}
def main():
 p=argparse.ArgumentParser(); p.add_argument("--date",required=True); p.add_argument("--difficulty",choices=SIZES,required=True); p.add_argument("--approved-easy",default="clues/approved-first-puzzle.json"); p.add_argument("--approved-levels",default="clues/approved-medium-expert-clues.json"); p.add_argument("--approved-cornell",default="clues/approved-cornell-glossary-batch-001.json"); p.add_argument("--bird-clues",default="clues/species-clue-drafts.json"); p.add_argument("--knowledge-clues",default="clues/birding-knowledge-drafts.json"); p.add_argument("--rows",type=int); p.add_argument("--cols",type=int); p.add_argument("--words",type=int,default=9); p.add_argument("--out")
 a=p.parse_args(); rr,cc=SIZES[a.difficulty]; R=a.rows or rr; C=a.cols or cc
 if not(3<=R<=21 and 3<=C<=21):p.error("Grid dimensions must be between 3 and 21")
 cornell_paths=sorted(set([a.approved_cornell,*map(str,Path("clues").glob("approved-cornell-glossary-batch-*.json"))]))
 items=load([a.approved_easy,a.approved_levels,*cornell_paths,a.bird_clues,a.knowledge_clues],a.difficulty)
 if len(items)<6:raise SystemExit(f"Only {len(items)} approved {a.difficulty} clues found; at least 6 required.")
 seed=int(a.date.replace("-",""))+{"easy":101,"medium":202,"expert":303}[a.difficulty]
 g,chosen=build(items,R,C,a.words,seed); puzzle=serialize(g,chosen,a.date,a.difficulty)
 default=f"puzzles/daily/{a.date}.json" if a.difficulty=="easy" else f"puzzles/daily/{a.date}-{a.difficulty}.json"
 out=Path(a.out or default)
 if out.exists():raise SystemExit(f"Refusing to overwrite existing puzzle: {out}")
 out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(puzzle,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 print(f"Wrote {out}: {len(chosen)} entries, {puzzle['grid']['rows']}x{puzzle['grid']['cols']}, {a.difficulty}; review required.")
if __name__=="__main__":main()
