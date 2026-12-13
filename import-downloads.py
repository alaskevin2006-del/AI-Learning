"""Copy recognized course downloads into the archive intake. Python 3.11+, standard library."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import sqlite3
from contextlib import closing
import tempfile
from urllib.parse import unquote
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent
ALIASES = {
    'coa': r'计算机组成原理|计组|(?<![a-z0-9])coa(?![a-z0-9])',
    'biochemical-computing': r'酶促生化反应计算机|生化计算机|biochemical-computing',
    'discrete-math': r'离散数学|离散数学教程|(?<![a-z0-9])discrete[-_ ]math(?:ematics)?(?![a-z0-9])',
    'dsa': r'数据结构|(?<![a-z0-9])dsa(?![a-z0-9])|(?<![a-z0-9])data[-_ ]structures?(?![a-z0-9])',
}
TYPES = {'.md','.zip','.pdf','.ppt','.pptx','.doc','.docx','.txt','.m4a','.mp3','.wav'}

def downloads():
    if os.name != 'nt':
        return Path.home()/'Downloads'
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
            r'Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders') as key:
        try:
            value = winreg.QueryValueEx(key,'{374DE290-123F-4565-9164-39C4925E467B}')[0]
        except FileNotFoundError:
            return Path.home()/'Downloads'
    return Path(os.path.expandvars(value))

def identifying_lines(raw):
    text = raw.decode('utf-8-sig',errors='replace')
    return '\n'.join(line for line in text.splitlines()[:35] if re.match(
        r'^\s*(?:#\s+|course_id\s*:|title\s*:|[-* ]*课程[：:])',line,re.I))

def classify(path,root=ROOT):
    clues = [unquote(path.name)]
    if re.match(r'ai-learning-rules-', path.name, re.I):
        return []
    if path.suffix.lower() in ('.md','.txt'):
        with path.open('rb') as f:clues.append(identifying_lines(f.read(8192)))
    elif path.suffix.lower()=='.pdf' and path.with_suffix('.md').is_file():
        if path.with_suffix('.md').is_symlink():
            return []
        with path.with_suffix('.md').open('rb') as f:
            clues.append(identifying_lines(f.read(8192)))
    elif path.suffix.lower()=='.zip':
        with ZipFile(path) as z:
            # Account exports may include unrelated chats beside course attachments.
            # Check the complete directory before using any member as a course clue.
            if any(re.fullmatch(r'(?:chatgpt[-_])?conversations(?:[-_]?\d+)?\.json|chat\.html',
                                item.filename.rsplit('/', 1)[-1], re.I)
                   for item in z.infolist()):
                return []
            for member in z.infolist():
                clues.append(unquote(member.filename))
                if member.filename.lower().endswith('.md') and len(clues)<200 and member.file_size<=1024*1024:
                    with z.open(member) as f:clues.append(identifying_lines(f.read(8192)))
    text='\n'.join(clues)
    matches = {course for course, pattern in ALIASES.items() if re.search(pattern, text, re.I)}
    for index in (root/'courses').glob('*/*--index.md'):
        slug = index.parent.name
        if re.search(r'(?<![a-z0-9])'+re.escape(slug)+r'(?![a-z0-9])', text, re.I):
            matches.add(slug)
    for chapter in root.glob('*/*/'):
        if not chapter.name[:2].isdigit() or not path.name.startswith(chapter.name+'-'):
            continue
        for slug, pattern in ALIASES.items():
            if re.fullmatch(pattern, chapter.parent.name, re.I):
                matches.add(slug)
    return sorted(matches)

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def referenced_images(source, root):
    """Only collect same-directory images explicitly linked by recognized notes."""
    owners = {}
    for note in source.glob('*.md'):
        if note.is_symlink() or not note.is_file():
            continue
        try:
            courses = classify(note,root)
            if not courses:
                continue
            body = note.read_text('utf-8-sig',errors='replace')
        except OSError as exc:
            print('无法读取附件来源：',note.name,exc)
            continue
        for name in re.findall(r'\]\(([^/\\\\:()\n]+\.(?:webp|png|jpe?g))\)',body,re.I):
            owners.setdefault(name.casefold(),set()).update(courses)
    return owners


def collect(source,root,db,preview=False):
    if not source.is_dir():raise ValueError('下载目录不存在：'+str(source))
    count=0
    owners = referenced_images(source,root)
    for p in sorted(source.iterdir()):
        linked = owners.get(p.name.casefold())
        if not p.is_file() or p.is_symlink() or p.name.startswith(('~$','.')) or (not linked and p.suffix.lower() not in TYPES):continue
        try:
            before=p.stat()
            matches=sorted(linked) if linked else classify(p,root)
            if not matches:continue
            if len(matches)!=1:
                print('涉及多科，保留在下载区：',p.name);continue
            course=matches[0];h=digest(p)
            previous_course = 'data-structures' if course=='dsa' else course
            if db.execute('select 1 from seen where course in (?,?) and hash=?',(course,previous_course,h)).fetchone():continue
            if preview:
                print(course,p.name);count+=1;continue
            session_zip = re.fullmatch(re.escape(course)+r'--s\d{8}-[a-f0-9]{6}--archive(?: \(\d+\))?\.zip', p.name)
            folder = root/'inbox' if session_zip else root/'inbox'/course
            folder.mkdir(parents=True,exist_ok=True)
            name = re.sub(r' \(\d+\)(?=\.zip$)', '', p.name) if session_zip else p.name
            dest=folder/name
            if dest.exists() and digest(dest)!=h:
                dest=folder/(p.stem[:150]+'--'+h[:16]+p.suffix)
            if not dest.exists():
                with tempfile.NamedTemporaryFile(dir=folder,delete=False,suffix='.part') as tmp:
                    stage=Path(tmp.name)
                try:
                    shutil.copyfile(p,stage)
                    if digest(stage)!=h or before.st_mtime_ns!=p.stat().st_mtime_ns:
                        raise ValueError('下载仍在变化')
                    os.link(stage,dest)
                finally:stage.unlink(missing_ok=True)
            if digest(dest)!=h:raise ValueError('目标冲突，请人工核对')
            with db:db.execute('insert or ignore into seen values(?,?)',(course,h))
            print('已接收：',dest.relative_to(root));count+=1
        except (OSError,ValueError,BadZipFile,RuntimeError) as exc:print('已跳过：',p.name,str(exc))
    return count

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path)
    parser.add_argument('--preview',action='store_true')
    args=parser.parse_args()
    base=Path(os.environ.get('LOCALAPPDATA', Path.home()/'.local'/'state'))/'AI-Learning'
    base.mkdir(parents=True,exist_ok=True)
    name=hashlib.sha256(os.fsencode(str(ROOT))).hexdigest()[:16]
    with closing(sqlite3.connect(base/(name+'.sqlite3'))) as db:
        db.execute('create table if not exists seen(course text,hash text,primary key(course,hash))')
        print('本次匹配的新增文件数：',collect(args.source or downloads(),ROOT,db,args.preview))
if __name__=='__main__':main()
