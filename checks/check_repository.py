"""Read-only audit. Reports broken evidence separately from structural errors."""
from collections import defaultdict
from pathlib import Path
import re
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
archive = runpy.run_path(str(ROOT/'archive-learning.py'))


def audit(root):
    docs = {}
    problems = []
    missing = defaultdict(set)
    for p in (root/'courses').rglob('*.md'):
        data = p.read_bytes()
        if not data.decode('utf-8-sig').startswith('---') and '--' not in p.stem:
            continue  # Retained original course material
        meta, body = archive['parse'](data)
        c = p.relative_to(root/'courses').parts[0]
        if meta.get('id') != p.stem or meta.get('course_id') != c or p.stem in docs:
            problems.append(f'{p.name}: ID、路径或课程不一致')
        if meta.get('type') in ('state','issues'):
            rows=re.findall(r'^\|\s*((?:[a-z0-9-]+--)?m\d+--[kq]\d+)\s*\|',body,re.M)
            if len(rows)!=len(set(rows)):
                problems.append(f'{p.name}: 当前视图有重复行')
        docs[p.stem] = (meta,body)
        for url in re.findall(r'\[[^\]]*\]\(([^)]+)\)',body):
            path=url.split('#')[0]
            if path and '://' not in path and path.endswith(('.md','.pdf')) and not (p.parent/path).is_file():
                problems.append(f'{p.name}: 找不到 {url}')
    for key,(meta,body) in docs.items():
        if meta.get('type')=='settlement':
            index=docs.get(meta['course_id']+'--index')
            if not index or key not in index[1]:
                problems.append(f'{key}: 课程索引尚未收录，核对结算后更新入口')
        for field in ('amends','continues'):
            parent=meta.get(field)
            if parent and archive['settlement_id'](meta['course_id'],parent) not in docs:
                missing[parent].add(key)
        for target,anchor in archive['REF'].findall(body):
            if target not in docs:
                missing[target].add(key)
            elif not re.search(r'(?:^#{1,6}\s+'+re.escape(anchor)+r'(?:\s|$)|id=["\x27]'+re.escape(anchor)+r'["\x27])',docs[target][1],re.I|re.M):
                missing[target+'#'+anchor].add(key)
    return docs, problems, missing


if __name__=='__main__':
    docs,problems,missing=audit(ROOT)
    print(f'读取 {len(docs)} 个受管档案；结构问题 {len(problems)}；待核验引用 {len(missing)}')
    for problem in problems:print(problem)
    for ref, sources in sorted(missing.items()):print('待核验',ref,'←',', '.join(sorted(sources)))
    sys.exit(1 if problems else 2 if missing else 0)
