"""Validate a learning segment; publish immutable evidence only after a complete preflight."""
import argparse
from datetime import date
from pathlib import Path
import re
import sys
import tempfile
from zipfile import ZipFile, BadZipFile
import yaml
import chapter_store as store

ROOT = Path(__file__).resolve().parent
SLUG = r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*'
SESSION = r's\d{8}-[a-f0-9]{6}'
REF = re.compile(r'([a-z][a-z0-9-]*--(?:dialogue|recall|cognition|settlement|map))#([a-zA-Z0-9_-]+)')


def settlement_id(course, value):
    """Resolve same-course session shorthand without modifying historical evidence."""
    if not isinstance(value, str):
        return None
    if re.fullmatch(SESSION, value):
        value = course + '--' + value
    pattern = re.escape(course) + '--' + SESSION
    if re.fullmatch(pattern, value):
        return value + '--settlement'
    if re.fullmatch(pattern + '--settlement', value):
        return value
    return None


def require(ok, message):
    if not ok:
        raise ValueError(message)


def parse(data):
    lines = data.decode('utf-8-sig').splitlines()
    require(lines and lines[0] == '---' and '---' in lines[1:], '缺少 YAML 元数据')
    end = lines.index('---', 1)
    m = yaml.safe_load('\n'.join(lines[1:end]))
    require(isinstance(m, dict) and m.get('schema_version') == 1 and m.get('title'), '检查版本和标题')
    return m, '\n'.join(lines[end+1:])


def members(paths):
    for path in paths:
        if path.suffix.lower() == '.md':
            yield None, path.name, path.read_bytes()
            continue
        with ZipFile(path) as z:
            require(sum(i.file_size for i in z.infolist()) <= 64*1024*1024, '超大包请单独核对')
            for i in z.infolist():
                if i.is_dir():
                    continue
                require(i.filename.endswith('.md'), '复习源、PDF 和附件单独审核，不进入证据包')
                yield i.filename, i.filename.split('/')[-1], z.read(i)


def evidence(root, entries, apply=False):
    docs = {}
    texts = {}
    segments = set()
    for member, name, data in entries:
        m, body = parse(data)
        c, sid, kind = (m.get(k, '') for k in ('course_id','session_id','type'))
        require(re.fullmatch(SLUG,c) and re.fullmatch(SESSION,sid), f'{name}: 课程或归档段无效；初始化文件请单独审核')
        date.fromisoformat(sid[1:9])
        course = root/'courses'/c
        require((course/(c+'--index.md')).is_file(), f'{c}: 新课程须先审核索引及地图')
        segments.add((c,sid))
        unit, mod = m.get('unit_id'), m.get('module_id')
        fields = [c]
        if mod:
            require(unit and re.fullmatch(SLUG,unit) and re.fullmatch(r'm\d{2,}',mod), '模块 ID 无效')
            fields.extend([unit,mod])
        if unit:
            require(re.fullmatch(SLUG,unit), '单元 ID 无效')
            map_path = course/'units'/unit/f'{c}--{unit}--map.md'
            require(map_path.is_file(), f'缺少单元地图 {unit}')
            map_meta,map_body = parse(map_path.read_bytes())
            if mod:
                require(mod in map_body.lower(), f'地图未登记模块 {mod}')
            if m.get('map_revision') and m['map_revision'] != map_meta.get('revision'):
                raise ValueError('地图版本不同，保留原包供人工对照')
        fields.extend([sid,kind])
        key = '--'.join(fields)
        require(kind in ('settlement','dialogue','recall','cognition') and (kind!='cognition' or mod) and (kind!='settlement' or not mod), '非受支持的证据类型或作用域')
        require(key == m.get('id') and name == key+'.md', f'{name}: 名称与元数据不一致')
        require('created_at' in m, '缺少实际创建日期')
        if m['created_at'] is not None:
            date.fromisoformat(str(m['created_at']))
        if kind=='settlement':
            require(m.get('kind') in ('learning','amendment') and m.get('status') in ('complete','partial') and isinstance(m.get('scope'),list) and m['scope'], '结算字段不全')
            require(m.get('mode') in ('initial','continuation','targeted-review','comprehensive-review','mixed') or (m['kind']=='amendment' and m.get('mode') is None),'结算模式无效')
            require(all(isinstance(obj,str) and (obj==c or obj.startswith(c+'--')) for obj in m['scope']), '结算范围跨课程或 ID 无效')
        if kind=='dialogue':
            require(m.get('completeness') in ('unknown','excerpt','reconstructed','verbatim'),'缺少原文完整性声明')
        dest = course/'sessions'/sid/name
        require(dest.resolve().is_relative_to((root/'courses').resolve()), '异常归档路径')
        require(member is None or member==dest.relative_to(root).as_posix(),'ZIP 路径不符')
        require(dest not in docs or docs[dest]==data,'包内同名冲突')
        docs[dest] = data
        texts[key] = body
    require(len(segments)==1, '每次选择一个课程归档段')
    c,sid = segments.pop()
    directory = root/'courses'/c/'sessions'/sid
    settlement = directory/f'{c}--{sid}--settlement.md'
    require(settlement in docs or settlement.is_file(),'缺少结算，保留待处理')
    for dest,data in docs.items():
        require(not dest.exists() or dest.read_bytes()==data, '同 ID 异内容：'+dest.name)
    if all(dest.is_file() for dest in docs):
        return '已归档，同内容'
    require(not directory.exists(),'现有段只允许完全相同的重复导入；新增证据另建段')
    catalog = {p.stem:p for p in (root/'courses'/c).rglob('*.md')}
    for dest,data in docs.items():
        meta,body=parse(data)
        for field in ('continues','amends'):
            parent=meta.get(field)
            if parent:
                require(settlement_id(c,parent) in catalog, f'找不到 {field}: {parent}')
        if meta['type']=='settlement' and re.search(r'\b(?:independent|failed|resolved)\b', body):
            require(REF.search(body), '结算给出了验收结果但没有可定位证据')
        for key,anchor in REF.findall(body):
            target=texts.get(key)
            if target is None and key in catalog:
                target=catalog[key].read_text('utf-8-sig')
            require(target is not None and re.search(r'(?:^#{1,6}\s+'+re.escape(anchor)+r'(?:\s|$)|id=["\']'+re.escape(anchor)+r'["\'])',target,re.M|re.I),f'找不到证据 {key}#{anchor}')
    if apply:
        directory.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=directory.parent,prefix='.pending-') as tmp:
            stage=Path(tmp)/sid
            stage.mkdir()
            for dest,data in docs.items():
                (stage/dest.name).write_bytes(data)
            stage.rename(directory)
    return f'{len(docs)} 份证据'+('已归档；按结算核对 state/issues 和课程索引' if apply else '通过预检')


def initialize_chapters(root, course, entries, docs, apply):
    """Validate a first course with the existing transfer contract, then publish as a unit."""
    subject = root/store.COURSES[course]
    with tempfile.TemporaryDirectory(dir=root if apply else None, prefix='.pending-') as tmp:
        stage = Path(tmp)
        legacy_import(stage, entries, True)
        directory = stage/subject.name
        directory.mkdir()
        index = docs[course+'--index'][1]
        (directory/'README.md').write_bytes(index)
        for m, raw in docs.values():
            if m['type']!='map':
                continue
            unit = m['unit_id']
            title = str(m['title']).strip()
            require(re.fullmatch(r'[^\\/:*?"<>|\x00-\x1f]{1,70}', title) and not title.endswith('.'), '地图标题不能用作目录名')
            prefix = unit[2:]+'-' if re.fullmatch(r'ch\d+',unit) else ''
            folder = directory/(prefix+title)
            folder.mkdir()
            store.document(folder,'知识地图').write_bytes(raw)
            progress = b''
            for kind in ('state','issues'):
                item = docs.get(f'{course}--{unit}--{kind}')
                if item:
                    require(item[0]['map_revision']==m['revision'], '地图版本不一致')
                    progress += ('\n## '+store.KINDS[kind]+'\n\n').encode()+store.block(item[1])
            if progress:
                store.document(folder,'进度记录').write_bytes(progress)
        for m,_ in docs.values():
            if m['type'] in ('state','issues'):
                require(f"{course}--{m['unit_id']}--map" in docs, '初始视图缺少地图')
        evidence_files = [entry for entry in entries if docs[entry[1][:-3]][0]['type'] in
                          ('dialogue','settlement','cognition','recall')]
        if evidence_files:
            chapter_import(stage, evidence_files, True)
        if apply:
            directory.rename(subject)
    return '初始课程已归档' if apply else '初始课程通过预检'


def chapter_import(root, entries, apply=False):
    """Validate an old-format transfer in isolation and publish one chapter atomically."""
    docs = {}
    for member, name, raw in entries:
        meta, _ = parse(raw)
        key = meta.get('id')
        require(isinstance(key, str) and name == key+'.md', '名称与元数据不一致')
        require(docs.setdefault(key, (meta, raw)) == (meta, raw), '包内同 ID 冲突')
    courses = {meta.get('course_id') for meta, raw in docs.values()}
    require(len(courses)==1, '每次选择一门课程')
    course = courses.pop()
    require(course in store.COURSES, '新学科请先在 chapter_store.COURSES 登记中文名')
    subject = root/store.COURSES[course]
    require(subject.resolve().is_relative_to(root.resolve()), '学科目录越界')
    if not subject.exists():
        return initialize_chapters(root, course, entries, docs, apply)
    prior = {p:p.read_bytes() for p in subject.glob('*/*-学习历史.md')}
    existing = {}
    for path, meta, source, raw in store.sources(root, course, parse):
        key = meta['id']
        require(meta['course_id']==course and key not in existing and
                re.fullmatch(r'[a-z0-9-]+', key), '已有 ID 冲突或越界')
        existing[key] = (source, raw, path)
    # Historical multi-module cognition may lack a module ID. Recognize an
    # exact replay before applying the stricter rules for newly written records.
    if all(key in existing and m.get('session_id') and
           store.digest(raw) == existing[key][0] for key,(m,raw) in docs.items()):
        for member, name, _ in entries:
            sid = docs[name[:-3]][0]['session_id']
            require(member in (None, f'courses/{course}/sessions/{sid}/{name}'), 'ZIP 路径不符')
        return '已归档，同内容'
    # Preserve transfer validation (including paths and anchors) without creating
    # a permanent sessions tree. Rebuild only the selected course in a temp dir.
    with tempfile.TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        course_dir = scratch/'courses'/course
        course_dir.mkdir(parents=True)
        (course_dir/(course+'--index.md')).touch()
        for key, (source, raw, _) in existing.items():
            meta, _ = parse(raw)
            if meta['type']=='map':
                unit = meta['unit_id']
                require(re.fullmatch(SLUG, unit), '已有地图 ID 无效')
                dest = course_dir/'units'/unit
            elif meta['type'] in ('state','issues'):
                continue
            else:
                sid = meta['session_id']
                require(re.fullmatch(SESSION, sid), '已有段号无效')
                dest = course_dir/'sessions'/sid
            dest.mkdir(parents=True, exist_ok=True)
            if key in docs and store.digest(docs[key][1]) == source:
                raw = docs[key][1]  # original line endings and pre-migration links
            (dest/(key+'.md')).write_bytes(raw)
        history = []
        for member, name, data in entries:
            meta, _ = parse(data)
            if meta['type']=='index' and (subject/'README.md').read_bytes()==data:
                continue
            if meta['type'] in ('index','state','issues','map'):
                key = meta['id']
                require(key in existing and (existing[key][1]==data or
                        (meta['type']=='map' and store.digest(data)==existing[key][0])), '新地图或现行视图变更需单独审核：'+name)
                continue
            history.append((member,name,data))
        if not history:
            return '已归档，同内容'
        result = evidence(scratch, history)
        if result == '已归档，同内容':
            return result
    settlements = [m for m, _ in docs.values() if m['type']=='settlement']
    require(len(settlements)==1, '缺少唯一结算')
    settlement = settlements[0]
    units = {s.split('--')[1] for s in settlement['scope'] if '--' in s}
    units.update(m['unit_id'] for m,_ in docs.values() if m.get('unit_id'))
    require(len(units)==1, '跨章或章节不明，请人工选定主章并交叉引用')
    unit = units.pop()
    require(f'{course}--{unit}--map' in existing, '请先核对该章知识地图')
    folder = store.chapter_for(root, course, unit)
    require(folder.resolve().is_relative_to(subject.resolve()), '章节目录越界')
    target = store.document(folder,'学习历史')
    require(not target.is_symlink(), '学习历史路径异常')
    baseline = target.read_bytes() if target.exists() else None
    sid = settlement['session_id']
    require(baseline == prior.get(target), '预检期间学习历史已变化，请重试')
    heading = f'\n\n## {date.fromisoformat(sid[1:9])}　{settlement["title"]}\n'
    def order(item):
        meta = item[0]
        return (meta['type']=='settlement', meta.get('module_id') or '', list(store.KINDS).index(meta['type']))
    items = [(m,d) for m,d in docs.values() if m['type'] in store.KINDS and m.get('session_id')]
    sections = heading.encode() + b''.join(store.section(m,d) for m,d in sorted(items,key=order))
    if apply:
        store.append_history(folder, sections, baseline)
        return f'已合并到 {target.name}；请按证据核对进度记录'
    return f'{len(items)} 份证据通过预检 → {target.name}'


def import_segment(root, paths, apply=False):
    entries = list(members(paths))
    if (root/'courses').is_dir() and not (root/'计算机组成原理').exists():
        return legacy_import(root, entries, apply)
    return chapter_import(root, entries, apply)


def legacy_import(root, entries, apply=False):
    initial = {}
    history = []
    courses = set()
    for member, name, data in entries:
        m, _ = parse(data)
        c = m.get('course_id','')
        require(re.fullmatch(SLUG,c), '课程 ID 无效')
        courses.add(c)
        kind = m.get('type')
        if kind not in ('index','map','issues','state'):
            history.append((member,name,data))
            continue
        fields = [c]
        folder = Path('courses')/c
        if kind!='index':
            unit = m.get('unit_id','')
            require(re.fullmatch(SLUG,unit), '单元 ID 无效')
            fields.append(unit)
            folder = folder/'units'/unit
            if kind=='map':
                require(isinstance(m.get('revision'),int) and m['revision']>0,'地图版本无效')
            else:
                require('updated_at' in m and 'map_revision' in m,'当前视图缺少版本或日期')
        key = '--'.join(fields+[kind])
        path = folder/(key+'.md')
        require(name==path.name and m.get('id')==key and member in (None,path.as_posix()), '初始化档案名称或路径不符')
        require(initial.setdefault(path,data)==data,'初始化文件冲突')
    require(len(courses)==1,'每次选择同一门课程的材料')
    c=courses.pop()
    course=root/'courses'/c
    require(course.resolve().is_relative_to(root.resolve()),'课程目录越界')
    if course.exists():
        for path,data in initial.items():
            require((root/path).is_file() and (root/path).read_bytes()==data,
                    '新地图或现行视图变更需单独审核：'+path.name)
        return evidence(root,history,apply) if history else '已归档，同内容'
    require(Path('courses')/c/(c+'--index.md') in initial,'首次建课缺少已审核的课程索引')
    if apply:
        (root/'courses').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root/'courses' if apply else None,prefix='.pending-') as temp:
        stage=Path(temp)
        for path,data in initial.items():
            (stage/path).parent.mkdir(parents=True,exist_ok=True)
            (stage/path).write_bytes(data)
        if history:
            evidence(stage,history,True)
        if apply:
            (stage/'courses'/c).rename(course)
    return f'首次建课 {c}：{len(initial)} 份初始视图、{len(history)} 份证据' + ('已归档' if apply else '通过预检')


def add_note(root, chapter, path, when, apply=False):
    """Append a reviewed, self-contained incremental note. No mastery inference."""
    folder = (root/chapter).resolve()
    require(folder.is_dir() and folder.parent.parent==root.resolve()
            and folder.parent.name in store.COURSES.values() and folder.name!='授课',
            '指定已有的 学科/章节 目录')
    require(path.suffix.lower()=='.md', '只接收 Markdown 增量')
    day = date.fromisoformat(when)
    target = store.document(folder, '学习历史')
    raw = path.read_bytes()
    body = raw.decode('utf-8-sig').strip()
    require(body and not body.startswith('---') and '<!-- record ' not in body and
            '<!-- /record -->' not in body, '请单独审核结构化或空白记录')
    baseline = target.read_bytes() if target.exists() else None
    current = (baseline or b'').decode('utf-8-sig').replace('\r\n','\n')
    if f'<!-- 原件 SHA-256 {store.digest(raw)} -->' in current:
        return '相同原件已收录，请核对是否为另一次实际学习'
    if body.replace('\r\n','\n') in current:
        return '与已有正文重叠，请核对实际事件'
    require(not re.search(r'\]\((?!https?://|#|sandbox:)',body), '含本地附件或相对链接，先人工核对')
    require(not re.search(r'合订|合并|整合稿|累计',body[:200]), '累计稿需人工核对重叠范围')
    dates = re.findall(r'^## (\d{4}-\d{2}-\d{2})',current,re.M)
    if dates:
        require(day >= date.fromisoformat(max(dates)), '早期记录请按实际时间人工插入')
    if apply:
        header = f'\n\n## {day}　{path.stem}\n\n<!-- 原件 SHA-256 {store.digest(raw)} -->\n\n'
        store.append_history(folder,header.encode()+raw+b'\n',baseline)
    return ('已追加到 ' if apply else '通过预检，请核对日期和部分重叠后再写入 ')+target.name


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files',nargs='+',type=Path)
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--chapter',type=Path,help='单篇过程记录的学科/章节目录')
    parser.add_argument('--date',help='学习日期 YYYY-MM-DD，与 --chapter 配合')
    args=parser.parse_args()
    try:
        if args.chapter or args.date:
            require(args.chapter and args.date and len(args.files)==1,'需一份增量稿、章节和实际日期')
            print(add_note(ROOT,args.chapter,args.files[0],args.date,args.apply))
        else:
            print(import_segment(ROOT,args.files,args.apply))
    except (OSError,ValueError,TypeError,KeyError,BadZipFile,yaml.YAMLError) as err:
        sys.exit(str(err))
