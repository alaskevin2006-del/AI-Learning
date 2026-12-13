"""Read-only audit. Reports broken evidence separately from structural errors."""
from collections import defaultdict
from pathlib import Path
import csv
import re
import runpy
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import chapter_store as store
archive = runpy.run_path(str(ROOT/'archive-learning.py'))


def missing_links(root, document, body):
    """Check repository-relative inline links, including local evidence images."""
    for url in re.findall(r'\[[^\]]*\]\(([^)\n]+)\)', body):
        link = urlsplit(url.strip('<>'))
        if link.scheme or link.netloc or not link.path:
            continue
        relative = Path(unquote(link.path))
        if relative.suffix.lower() not in {'.md', '.pdf', '.webp', '.png', '.jpg', '.jpeg', '.svg'}:
            continue
        target = (document.parent / relative).resolve()
        if not target.is_relative_to(root.resolve()) or not target.is_file():
            yield f'{document.relative_to(root)}: 找不到仓库内文件 {url}'


def audit(root):
    docs = {}
    problems = []
    missing = defaultdict(set)
    for course, name in store.COURSES.items():
        subject = root/name
        if not subject.exists():
            continue
        for path, meta, source, raw in store.sources(root, course, archive['parse']):
            key = meta['id']
            if key in docs or meta['course_id'] != course:
                problems.append(f'{path}: 重复 ID 或课程不符 {key}')
            _, body = archive['parse'](raw)
            if meta['type'] in ('map','state','issues'):
                unit = meta['unit_id']
                if path.parent != store.chapter_for(root, course, unit):
                    problems.append(f'{path.name}: 章节归属错误')
                rows = re.findall(r'^\|\s*((?:[a-z0-9-]+--)?m\d+--(?:[kq]\d+|candidate-[a-f0-9]+))\s*\|',body,re.M)
                if len(rows)!=len(set(rows)) and meta['type']!='map':
                    problems.append(f'{path.name}: 当前视图有重复行')
            docs[key] = (meta,body)
        for p in subject.rglob('*.md'):
            problems.extend(missing_links(root,p,p.read_text('utf-8-sig')))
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
        problems.extend(missing_links(root, p, body))
    for p in (root/'checkpoints').rglob('*.md'):
        problems.extend(missing_links(root, p, p.read_text('utf-8-sig')))
    migration = root/'history/20261213/路径对照.csv'
    if migration.is_file():
        with migration.open(encoding='utf-8-sig',newline='') as stream:
            rows = csv.reader(stream)
            next(rows)
            for old, _, target, _ in rows:
                if '!' in old:
                    continue
                if not (root/target).is_file():
                    problems.append(f'迁移目标缺失 {target}')
                if re.match(r'courses/[^/]+/(units|sessions)/', old) and Path(old).stem not in docs:
                    problems.append(f'未找到原始记录 {old}')
    for key,(meta,body) in docs.items():
        if meta.get('type') in ('issues','state'):
            map_id = meta['course_id']+'--'+meta['unit_id']+'--map'
            if map_id not in docs or docs[map_id][0]['revision'] != meta.get('map_revision'):
                problems.append(f'{key}: 地图或版本不符')
        if meta.get('type')=='settlement' and (root/'courses').is_dir():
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
