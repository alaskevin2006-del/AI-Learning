"""Snapshot worktree bytes or compare a worktree against a previous snapshot."""
import argparse
import csv
import difflib
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

def digest(data):
    return hashlib.sha256(data).hexdigest()

def scan(root):
    return {p.relative_to(root).as_posix():digest(p.read_bytes()) for p in root.rglob('*')
            if '.git' not in p.relative_to(root).parts and p.is_file()}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['snapshot','compare','restore'])
    parser.add_argument('root',type=Path)
    parser.add_argument('folder',type=Path)
    args=parser.parse_args()
    root=args.root.resolve()
    folder=args.folder.resolve()
    if folder.is_relative_to(root):
        parser.error('Store the snapshot outside the worktree')
    folder.mkdir(parents=True,exist_ok=True)
    archive=folder/'before.zip'
    manifest=folder/'before.json'
    if args.mode=='restore':
        if root.exists() and any(root.iterdir()):
            parser.error('Restore into an empty directory to protect subsequent edits')
        root.mkdir(parents=True,exist_ok=True)
        expected=json.loads(manifest.read_text('utf8'))
        with ZipFile(archive) as z:
            if set(z.namelist())!=set(expected):
                raise ValueError('Unexpected snapshot members')
            for name,h in expected.items():
                target=(root/name).resolve()
                if not target.is_relative_to(root) or target==root:
                    raise ValueError('Invalid snapshot path')
                data=z.read(name)
                if digest(data)!=h:raise ValueError('Invalid backup: '+name)
                target.parent.mkdir(parents=True,exist_ok=True)
                with target.open('xb') as output:output.write(data)
        if scan(root)!=expected:raise ValueError('Restored content mismatch')
        print('Restored and verified',len(expected),'files')
        return
    current=scan(root)
    if args.mode=='snapshot':
        with ZipFile(archive,'x',ZIP_DEFLATED) as z:
            for name in current:
                z.write(root/name,name)
        with ZipFile(archive) as z:
            if {n:digest(z.read(n)) for n in z.namelist()}!=current:
                raise RuntimeError('Snapshot differs from inventory')
        manifest.write_text(json.dumps(current,ensure_ascii=False,indent=2),'utf8')
        return
    before=json.loads(manifest.read_text('utf8'))
    locations={}
    for name,h in current.items():
        locations.setdefault(h,[]).append(name)
    changes=[]
    diffs=[]
    with ZipFile(archive) as z:
        for n,h in before.items():
            old=z.read(n)
            if digest(old)!=h:
                raise ValueError('Invalid backup: '+n)
            if current.get(n)==h:
                status='unchanged'
            elif n in current:
                status='edited'
                if Path(n).suffix.lower() in ('.md','.txt','.py','.cmd','.bat','.json','.yml','.yaml','.csv') or n=='.gitignore':
                    diffs.extend(difflib.unified_diff(old.decode('utf-8-sig').splitlines(True),(root/n).read_text('utf-8-sig').splitlines(True),fromfile='before/'+n,tofile='after/'+n))
            else:
                status='relocated/equal' if h in locations else 'missing'
            changes.append([status,n,h,current.get(n,''),' | '.join(locations.get(h,[]))])
    changes.extend(['new',n,'',h,n] for n,h in current.items() if n not in before)
    with (folder/'comparison.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['status','path','before_sha256','after_sha256','equal_content_at']);w.writerows(changes)
    (folder/'text.diff').write_text(''.join(diffs),'utf8')
    print({s:sum(r[0]==s for r in changes) for s in sorted({r[0] for r in changes})})
    if any(r[0]=='missing' for r in changes):
        raise SystemExit(2)

if __name__=='__main__':main()
