"""Publish a reviewed chapter Markdown and its locally rendered PDF together."""
import argparse
from contextlib import ExitStack
from difflib import unified_diff
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import chapter_store as store

ROOT = Path(__file__).resolve().parent


def render(source, destination, tmp):
    # Local, self-contained Markdown. Attachments and Mermaid require separate visual review.
    text = source.read_text('utf-8-sig')
    if re.search(r'!\[|<img\b|^\s*\x60{3,}(?:mermaid|dot|plantuml)\b',text,re.I|re.M):
        raise ValueError('含外部图像或图形源码；请核对附件，用支持该图形的工具生成配套 PDF，保留待审核源。')
    browser = next((str(p) for p in [
        os.environ.get('CHROME_PATH'), shutil.which('chromium'),shutil.which('google-chrome'),
        Path(os.environ.get('ProgramFiles',''))/'Google/Chrome/Application/chrome.exe',
        Path(os.environ.get('ProgramFiles(x86)',''))/'Microsoft/Edge/Application/msedge.exe',
    ] if p and Path(p).is_file()),None)
    if not browser or not shutil.which('pandoc'):
        raise ValueError('本地渲染需要 Pandoc 和 Chromium 浏览器，可用 CHROME_PATH 指定浏览器')
    html=subprocess.run(['pandoc','--sandbox','-f','markdown-raw_html-raw_tex-yaml_metadata_block','-t','html5','--math-method=mathml'],input=text.encode(),stdout=subprocess.PIPE,check=True).stdout
    page=tmp/'print.html'
    page.write_bytes(('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'"><style>@page{size:A4;margin:20mm}body{font:12pt/1.58 "Microsoft YaHei",sans-serif;color:#192329}h1{font-size:21pt}h2{font-size:15pt;color:#25504e}h1,h2,h3{break-after:avoid}tr,figure,math{break-inside:avoid}table{border-collapse:collapse}td,th{padding:4px 10px;border-bottom:1px solid #aaa}pre{white-space:pre-wrap}blockquote{margin-left:0;border-left:3px solid #80928b;padding-left:12px}</style><body>').encode()+html+b'</body></html>')
    subprocess.run([browser,'--headless','--disable-gpu','--disable-background-networking','--no-pdf-header-footer',
                    '--user-data-dir='+str(tmp/'profile'),'--print-to-pdf='+str(destination),page.as_uri()],
                   check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,timeout=90)
    if not destination.read_bytes().startswith(b'%PDF-'):
        raise ValueError('PDF 生成失败')


def publish(root, course, source, base=None, apply=False):
    if not re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*',course):
        raise ValueError('请使用已登记课程 ID')
    if source.suffix.lower()!='.md' or not source.stat().st_size:
        raise ValueError('需要非空的章节 Markdown')
    if course in store.COURSES and (root/store.COURSES[course]).is_dir():
        name = source.stem.removesuffix('-复习')
        directory = root/store.COURSES[course]/name
        if not directory.is_dir() or source.name != name+'-复习.md':
            raise ValueError('请用章目录名加 -复习.md，例如 03-运算方法与运算器-复习.md')
        dest = store.document(directory,'复习')
        if not dest.exists() and any(directory.glob('*-复习*pdf')):
            raise ValueError('缺少正式旧源，请先确认已有 PDF 对应的源文件')
    elif (root/'courses'/course/(course+'--index.md')).is_file():
        directory=root/'review'/course
        dest=directory/source.name
    else:
        raise ValueError('请使用已登记课程 ID')
    pdf=dest.with_suffix('.pdf')
    if not directory.resolve().is_relative_to(root.resolve()) or dest.is_symlink() or pdf.is_symlink():
        raise ValueError('复习材料目标路径异常')
    if source.resolve()==dest.resolve():
        raise ValueError('请在收件箱或下载区编辑候选源，保留正式旧源')
    old=dest.read_bytes() if dest.is_file() else None
    prefix=re.match(r'^(\d+)-',source.name)
    if old is None and prefix and any(directory.glob(prefix[1]+'-*-复习.*')):
        raise ValueError('该章节已有复习材料，请复用原名并核对旧源')
    if old is None and (base or pdf.exists()):
        raise ValueError('缺少正式旧源，请恢复旧源，候选增量保留在原位置')
    if old is None and (root/'.git').exists():
        history=subprocess.check_output(['git','log','-1','--format=%H','--',dest.relative_to(root).as_posix()],cwd=root)
        if history.strip():
            raise ValueError('Git 中有旧源，需先恢复原版本')
    if old is not None and (not base or base.read_bytes()!=old):
        raise ValueError('缺少本次编辑所依据的相同旧源，禁止覆盖')
    new=source.read_bytes()
    if old is not None:
        print('\n'.join(unified_diff(old.decode('utf-8-sig').splitlines(),new.decode('utf-8-sig').splitlines(),fromfile='现行源',tofile='候选源',lineterm='')))
    if not apply:
        return '完成基线检查；核对范围、旧认识和证据后使用 --apply'
    directory.mkdir(parents=True,exist_ok=True)
    lock=directory/'.review.lock'
    with ExitStack() as cleanup:
        lock.touch(exist_ok=False)
        cleanup.callback(lock.unlink)
        with tempfile.TemporaryDirectory(dir=directory,prefix='.pending-') as tmp:
            tmp=Path(tmp)
            staged=tmp/'source.md'
            staged.write_bytes(new)
            rendered=tmp/'review.pdf'
            render(staged,rendered,tmp)
            if (dest.read_bytes() if dest.exists() else None)!=old:
                raise ValueError('正式源在渲染期间发生变化')
            if old is not None:
                backup=Path(tempfile.mkdtemp(prefix='ai-learning-review-'))
                shutil.copy2(dest,backup/dest.name)
                if pdf.exists(): shutil.copy2(pdf,backup/pdf.name)
                print('前一版本保存在',backup)
            os.replace(staged,dest)
            try:
                os.replace(rendered,pdf)
            except OSError:
                if old is None: dest.unlink()
                else: shutil.copy2(backup/dest.name,dest)
                raise
    return str(pdf)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('course')
    parser.add_argument('source',type=Path)
    parser.add_argument('--base',type=Path)
    parser.add_argument('--apply',action='store_true')
    args=parser.parse_args()
    try:
        print(publish(ROOT,args.course,args.source,args.base,args.apply))
    except (ValueError,OSError,subprocess.SubprocessError) as err:
        sys.exit(str(err))
