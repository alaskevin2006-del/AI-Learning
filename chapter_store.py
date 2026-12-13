"""Chapter documents. Keep legacy evidence metadata inside the corresponding text."""
from pathlib import Path
import hashlib
import os
import re
import tempfile
from contextlib import contextmanager

COURSES = {'coa': '计算机组成原理', 'discrete-math': '离散数学', 'dsa': '数据结构与算法',
           'biochemical-computing': '酶促生化反应计算机', 'english': '英语'}
KINDS = {'dialogue': '学习对话', 'recall': '独立复述', 'cognition': '认知演化',
         'settlement': '阶段结算', 'state': '学习进度', 'issues': '认知问题'}
BLOCK = re.compile(rb'(?m)^<!-- record ([a-f0-9]{64}) ([a-f0-9]{64})\n(---\n.*?\n---\n)-->\n(.*?)\n<!-- /record -->$', re.S)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def chapter_for(root, course, unit):
    directory = root / COURSES[course]
    if re.fullmatch(r'ch\d+', unit):
        prefix = unit[2:] + '-'
    else:
        import yaml
        matches = []
        for path in directory.glob('*/*-知识地图.md'):
            text = path.read_text('utf-8-sig')
            if text.startswith('---') and yaml.safe_load(text.split('---', 2)[1]).get('unit_id') == unit:
                matches.append(path.parent)
        if len(matches) != 1:
            raise ValueError(f'{course} {unit} 缺少唯一专题地图')
        return matches[0]
    matches = [p for p in directory.glob(prefix + '*') if p.is_dir()]
    if len(matches) != 1:
        raise ValueError(f'{course} {unit} 缺少唯一章节目录，请先核对章节名称')
    return matches[0]


def document(folder, purpose):
    return folder / f'{folder.name}-{purpose}.md'


def block(data, original=None):
    # The YAML is for lookup and compatibility. Only the body is rendered.
    normalized = data.removeprefix(b'\xef\xbb\xbf').replace(b'\r\n', b'\n')
    header, sep, body = normalized.partition(b'\n---\n')
    if not sep or not header.startswith(b'---\n'):
        raise ValueError('缺少元数据边界')
    source = digest(original if original is not None else data)
    return (f'<!-- record {source} {digest(normalized)}\n'.encode() +
            header + sep + b'-->\n' + body + b'\n<!-- /record -->\n')


def records(path):
    data = path.read_bytes().replace(b'\r\n', b'\n')
    matches = list(BLOCK.finditer(data))
    if len(matches) != data.count(b'<!-- record ') or len(matches) != data.count(b'<!-- /record -->'):
        raise ValueError(f'{path.name} 记录边界损坏')
    for match in matches:
        source, expected, header, body = match.groups()
        raw = header + body
        if '学习历史' in path.name and digest(raw) != expected.decode():
            raise ValueError(f'{path.name} 原始记录发生变化，先核对备份')
        yield source.decode(), raw


def sources(root, course, parse):
    directory = root / COURSES[course]
    for path in sorted(directory.glob('*/*.md')):
        if path.name == f'{path.parent.name}-知识地图.md':
            data = path.read_bytes()
            yield path, parse(data)[0], digest(data), data
        elif path.name in (f'{path.parent.name}-学习历史.md', f'{path.parent.name}-进度记录.md'):
            for source, raw in records(path):
                yield path, parse(raw)[0], source, raw


def section(meta, raw):
    label = KINDS[meta['type']]
    if meta.get('completeness'):
        label += ' · ' + {'verbatim':'逐字', 'excerpt':'节选', 'unknown':'完整性未知',
                          'reconstructed':'重建'}[meta['completeness']]
    if meta.get('module_id'):
        label = '模块 ' + meta['module_id'][1:] + ' · ' + label
    return ('\n### ' + label + '\n\n').encode() + block(raw)


@contextmanager
def exclusive(path):
    path.touch(exist_ok=False)
    try:
        yield
    finally:
        path.unlink(missing_ok=True)


def append_history(folder, sections, expected):
    path = document(folder, '学习历史')
    with exclusive(folder/'.archive.lock'):
        current = path.read_bytes() if path.exists() else None
        if current != expected:
            raise ValueError('学习历史已更新，请重新预检')
        with tempfile.TemporaryDirectory(dir=folder, prefix='.pending-') as tmp:
            draft = Path(tmp) / path.name
            head = current if current is not None else f'# {folder.name} · 学习历史\n'.encode()
            draft.write_bytes(head + sections)
            list(records(draft))
            os.replace(draft, path)

