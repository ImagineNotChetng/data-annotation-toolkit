import argparse
from pathlib import Path
import math

def valid(line):
    try:
        c,x,y,w,h=map(float,line.split())
        return all(map(math.isfinite,(c,x,y,w,h))) and c>=0 and c.is_integer() and w>0 and h>0 and x-w/2>=0 and x+w/2<=1 and y-h/2>=0 and y+h/2<=1
    except ValueError:
        return False

def audit(folder):
    return [(str(p),i) for p in sorted(Path(folder).glob("*.txt")) for i,line in enumerate(p.read_text().splitlines(),1) if not valid(line)]

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Validate YOLO labels")
    parser.add_argument("folder",type=Path)
    args=parser.parse_args()
    if not args.folder.is_dir(): parser.error("Folder does not exist")
    errors=audit(args.folder)
    for path,line in errors: print(f"{path}:{line}: invalid label")
    print(f"{len(errors)} invalid labels")
    raise SystemExit(bool(errors))
