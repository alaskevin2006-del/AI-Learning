"""Validate a learning segment; publish immutable evidence only after a complete preflight."""
import argparse
from datetime import date
from pathlib import Path
import re
import sys
import tempfile
from zipfile import ZipFile, BadZipFile
import yaml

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


def import_segment(root, paths, apply=False):
    entries = list(members(paths))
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


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files',nargs='+',type=Path)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    try:
        print(import_segment(ROOT,args.files,args.apply))
    except (OSError,ValueError,TypeError,KeyError,BadZipFile,yaml.YAMLError) as err:
        sys.exit(str(err))
