#!/usr/bin/env python3
"""
Bolt Bird Crossword — deterministic daily crossword builder.
Only clue records explicitly marked editorial_status="approved" and
verified=true are eligible for publication.
"""
import argparse, json, random, re
from pathlib import Path

def normalize(s):
    return re.sub(r"[^A-Z]", "", str(s).upper())

def load_candidates(paths):
    out, seen = [], set()
    for path in paths:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        records = data if isinstance(data, list) else data.get("records", [])
        for item in records:
            answer = normalize(item.get("answer", ""))
            if (3 <= len(answer) <= 11 and answer not in seen
                and item.get("verified") is True
                and item.get("editorial_status") == "approved"
                and item.get("clue")):
                seen.add(answer)
                out.append({**item, "answer": answer})
    return out

def can_place(grid, word, r, c, direction):
    n = len(grid); dr, dc = (0,1) if direction == "across" else (1,0)
    endr, endc = r + dr*(len(word)-1), c + dc*(len(word)-1)
    if r < 0 or c < 0 or endr >= n or endc >= n: return False
    # The cells immediately before/after an entry must be empty.
    br, bc = r-dr, c-dc
    ar, ac = endr+dr, endc+dc
    if 0 <= br < n and 0 <= bc < n and grid[br][bc] != "": return False
    if 0 <= ar < n and 0 <= ac < n and grid[ar][ac] != "": return False
    crossings = 0
    for i, ch in enumerate(word):
        rr, cc = r+dr*i, c+dc*i
        existing = grid[rr][cc]
        if existing not in ("", ch): return False
        if existing == ch: crossings += 1
        else:
            # No side-touching letters except at a real crossing.
            sides = [(-1,0),(1,0)] if direction == "across" else [(0,-1),(0,1)]
            for sr, sc in sides:
                nr, nc = rr+sr, cc+sc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] != "":
                    return False
    return crossings > 0 or not any(any(row) for row in grid)

def place(grid, word, r, c, direction):
    dr, dc = (0,1) if direction == "across" else (1,0)
    for i, ch in enumerate(word):
        grid[r+dr*i][c+dc*i] = ch

def build(candidates, size=9, max_words=10, seed=0):
    rng = random.Random(seed)
    # Prefer a balanced set of medium-length answers.
    candidates = sorted(candidates, key=lambda x: (abs(len(x["answer"])-6), x["answer"]))
    rng.shuffle(candidates)
    grid = [["" for _ in range(size)] for _ in range(size)]
    placed = []
    # Try many first-word anchors and greedy crossing placements.
    for first in candidates:
        if len(first["answer"]) > size: continue
        for direction in ("across", "down"):
            g = [["" for _ in range(size)] for _ in range(size)]
            start = (size-len(first["answer"]))//2
            r, c = (size//2, start) if direction == "across" else (start, size//2)
            place(g, first["answer"], r, c, direction)
            chosen = [{"item":first, "row":r, "col":c, "direction":direction}]
            remaining = [x for x in candidates if x["answer"] != first["answer"]]
            while len(chosen) < max_words:
                options = []
                for item in remaining:
                    w = item["answer"]
                    for rr in range(size):
                        for cc in range(size):
                            for d in ("across","down"):
                                dr,dc=(0,1) if d=="across" else (1,0)
                                # Candidate must cross at least one matching letter.
                                for i,ch in enumerate(w):
                                    pr,pc=rr+dr*i,cc+dc*i
                                    for er in range(size):
                                        for ec in range(size):
                                            if g[er][ec] == ch:
                                                sr,sc=er-dr*i,ec-dc*i
                                                if sr==rr and sc==cc and can_place(g,w,rr,cc,d):
                                                    options.append((item,rr,cc,d))
                                                    break
                                        else: continue
                                        break
                if not options: break
                # Choose an option with deterministic seeded tie-breaking.
                item,rr,cc,d = rng.choice(options)
                place(g,item["answer"],rr,cc,d)
                chosen.append({"item":item,"row":rr,"col":cc,"direction":d})
                remaining = [x for x in remaining if x["answer"] != item["answer"]]
            if len(chosen) >= min(6,max_words):
                return g, chosen
    raise RuntimeError("Could not build a connected grid. Add more approved clues or adjust grid size.")

def serialize(grid, chosen, date, puzzle_id):
    n=len(grid)
    # Crop to the occupied bounding box.
    cells=[(r,c) for r in range(n) for c in range(n) if grid[r][c]]
    r0=min(r for r,c in cells); r1=max(r for r,c in cells)
    c0=min(c for r,c in cells); c1=max(c for r,c in cells)
    cropped=[row[c0:c1+1] for row in grid[r0:r1+1]]
    starts={}
    for p in chosen:
        r,c=p["row"]-r0,p["col"]-c0
        starts[(r,c)]=p
    numbering={}; num=0
    for r in range(len(cropped)):
        for c in range(len(cropped[0])):
            if not cropped[r][c]: continue
            across=(c==0 or not cropped[r][c-1]) and c+1<len(cropped[0]) and cropped[r][c+1]
            down=(r==0 or not cropped[r-1][c]) and r+1<len(cropped) and cropped[r+1][c]
            if across or down:
                num+=1; numbering[(r,c)]=num
    entries=[]
    for (r,c),p in starts.items():
        entries.append({
            "number":numbering[(r,c)], "direction":p["direction"],
            "row":r, "col":c, "answer":p["item"]["answer"],
            "clue":p["item"]["clue"], "display_answer":p["item"].get("display_answer",p["item"]["answer"]),
            "source_urls":p["item"].get("source_urls",[])
        })
    solution=["".join(row) for row in cropped]
    playable=[["" if ch else None for ch in row] for row in cropped]
    return {
        "id":puzzle_id, "date":date, "title":"Bolt Bird Crossword",
        "edition":"Mini", "grid":{"rows":len(cropped),"cols":len(cropped[0]),"cells":playable},
        "entries":sorted(entries,key=lambda e:(e["number"],e["direction"])),
        "solution":solution, "status":"generated_review_required"
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--date",required=True,help="YYYY-MM-DD")
    ap.add_argument("--bird-clues",default="clues/species-clue-drafts.json")
    ap.add_argument("--knowledge-clues",default="clues/birding-knowledge-drafts.json")
    ap.add_argument("--size",type=int,default=9)
    ap.add_argument("--words",type=int,default=9)
    ap.add_argument("--out",default=None)
    args=ap.parse_args()
    candidates=load_candidates([args.bird_clues,args.knowledge_clues])
    if len(candidates)<6:
        raise SystemExit(f"Only {len(candidates)} approved clues found. Approve and verify at least 6 clue records first.")
    seed=int(args.date.replace("-",""))
    grid,placed=build(candidates,args.size,args.words,seed)
    puzzle=serialize(grid,placed,args.date,"bolt-"+args.date)
    out=Path(args.out or f"puzzles/daily/{args.date}.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(puzzle,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"Wrote {out} with {len(placed)} entries ({puzzle['grid']['rows']}x{puzzle['grid']['cols']}).")
if __name__=="__main__": main()
