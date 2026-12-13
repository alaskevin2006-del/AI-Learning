"""Local RC2 regression checks. Fixtures and generated files stay outside the repository."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import shutil
import sqlite3
from contextlib import closing
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
import chapter_store as store
archive = runpy.run_path(str(ROOT/'archive-learning.py'))['import_segment']
publish = runpy.run_path(str(ROOT/'review-learning.py'))['publish']
collect = runpy.run_path(str(ROOT/'import-downloads.py'))['collect']
SID = 's20261130-83583a'


class LocalTrial(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.root = self.tmp/'repo'
        self.course = self.root/'courses/coa'
        self.course.mkdir(parents=True)
        (self.course/'coa--index.md').write_text(
            '---\nschema_version: 1\ncourse_id: coa\nid: coa--index\ntype: index\ntitle: 计组\n---\n', 'utf8')
        self.chapter = store.chapter_for(ROOT, 'coa', 'ch03')
        maps = self.course/'units/ch03'
        maps.mkdir(parents=True)
        shutil.copy(store.document(self.chapter,'知识地图'), maps/'coa--ch03--map.md')
        self.downloads = self.tmp/'downloads'
        self.downloads.mkdir()
        parse = runpy.run_path(str(ROOT/'archive-learning.py'))['parse']
        self.docs = {}
        for _,raw in store.records(store.document(self.chapter,'学习历史')):
            meta,_ = parse(raw)
            if meta['session_id']==SID:
                self.docs[f"courses/coa/sessions/{SID}/{meta['id']}.md"] = raw
        self.pack = self.downloads/f'coa--{SID}--archive.zip'

    def pack_docs(self):
        with ZipFile(self.pack, 'w') as z:
            for name, data in self.docs.items():
                z.writestr(name,data)

    def test_intake_and_reimport(self):
        self.pack_docs()
        with closing(sqlite3.connect(':memory:')) as db:
            db.execute('create table seen(course text,hash text,primary key(course,hash))')
            self.assertEqual(collect(self.downloads,self.root,db,True),1)
            self.assertFalse((self.root/'inbox').exists())
            self.assertEqual(collect(self.downloads,self.root,db),1)
            self.assertEqual(collect(self.downloads,self.root,db),0)
        received = next((self.root/'inbox').rglob('*.zip'))
        archive(self.root,[received],False)
        self.assertFalse((self.course/'sessions').exists())
        archive(self.root,[received],True)
        self.assertIn('同内容',archive(self.root,[received],True))
        self.assertTrue(all((self.root/n).read_bytes()==v for n,v in self.docs.items()))
        key=next(iter(self.docs))
        self.docs[key]+=b'\n'
        self.pack_docs()
        with self.assertRaisesRegex(ValueError,'同 ID'):archive(self.root,[self.pack],True)
        self.assertNotEqual((self.root/key).read_bytes(),self.docs[key])

    def test_invalid_reference(self):
        key=next(k for k in self.docs if k.endswith('--settlement.md'))
        self.docs[key]=self.docs[key].replace(b'#d002',b'#absent')
        self.pack_docs()
        with self.assertRaisesRegex(ValueError,'找不到证据'):archive(self.root,[self.pack],True)
        self.assertFalse((self.course/'sessions'/SID).exists())

    def test_checkpoint_attachment_link(self):
        audit = runpy.run_path(str(ROOT/'checks/check_repository.py'))['audit']
        folder = self.root/'checkpoints/coa/ch03'
        folder.mkdir(parents=True)
        note = folder/'checkpoint.md'
        note.write_text('![原图](answer%20sheet.webp) [外部](https://example.org/figure.png)', 'utf8')
        self.assertTrue(any('answer%20sheet.webp' in p for p in audit(self.root)[1]))
        (folder/'answer sheet.webp').write_bytes(b'fixture')
        self.assertFalse(any('checkpoint.md' in p for p in audit(self.root)[1]))

    def test_loose_markdown_and_mixed_zip(self):
        paths=[]
        for name,data in self.docs.items():
            path=self.downloads/Path(name).name
            path.write_bytes(data)
            paths.append(path)
        archive(self.root,paths,True)
        self.assertIn('同内容',archive(self.root,paths,True))
        self.docs['review/coa/test.pdf']=b'%PDF'
        self.pack_docs()
        with self.assertRaisesRegex(ValueError,'PDF'):archive(self.root,[self.pack],True)

    def test_missing_settlement(self):
        del self.docs[next(k for k in self.docs if k.endswith('--settlement.md'))]
        self.pack_docs()
        with self.assertRaisesRegex(ValueError,'缺少结算'):archive(self.root,[self.pack],True)

    def test_initial_course(self):
        course=Path('biochemical-computing')
        self.docs = {f'courses/{course.name}/{course.name}--index.md':
                     (ROOT/'history/20261213/courses_biochemical-computing_biochemical-computing--index.md.txt').read_bytes()}
        parse = runpy.run_path(str(ROOT/'archive-learning.py'))['parse']
        for _,m,_,raw in store.sources(ROOT,course.name,parse):
            folder = 'sessions/'+m['session_id'] if 'session_id' in m else 'units/intro'
            self.docs[f"courses/{course.name}/{folder}/{m['id']}.md"] = raw
        self.pack_docs()
        archive(self.root,[self.pack],False)
        self.assertFalse((self.root/'courses'/course.name).exists())
        archive(self.root,[self.pack],True)
        self.assertTrue(all((self.root/n).read_bytes()==v for n,v in self.docs.items()))
        self.assertIn('同内容',archive(self.root,[self.pack],True))
        name=next(n for n in self.docs if n.endswith('--state.md'))
        self.docs[name]+=b'changed'
        self.pack_docs()
        with self.assertRaisesRegex(ValueError,'单独审核'):archive(self.root,[self.pack],True)
        self.assertNotEqual((self.root/name).read_bytes(),self.docs[name])

        self.docs[name]=self.docs[name].removesuffix(b'changed')
        self.pack_docs()
        fresh = self.tmp/'新库'
        fresh.mkdir()
        archive(fresh,[self.pack],False)
        self.assertFalse(list(fresh.iterdir()))
        archive(fresh,[self.pack],True)
        self.assertTrue(list(fresh.glob('*/*/*-学习历史.md')))
        self.assertIn('同内容',archive(fresh,[self.pack],True))
        self.assertFalse((fresh/'courses').exists())

    def test_course_alias_and_evidence_image(self):
        identify=runpy.run_path(str(ROOT/'import-downloads.py'))['classify']
        target=self.downloads/'dsa--ch01--map.md'
        target.write_text('# 数据结构','utf8')
        self.assertEqual(identify(target,ROOT),['dsa'])
        (self.downloads/'计组笔记.md').write_text('手写证据 [原图](answer.webp)','utf8')
        (self.downloads/'answer.webp').write_bytes(b'image fixture')
        (self.downloads/'other.webp').write_bytes(b'unrelated')
        with closing(sqlite3.connect(':memory:')) as db:
            db.execute('create table seen(course text,hash text,primary key(course,hash))')
            collect(self.downloads,self.root,db)
        self.assertTrue((self.root/'inbox/coa/answer.webp').is_file())
        self.assertFalse(list((self.root/'inbox').rglob('other.webp')))

    def test_account_export_stays_outside_intake(self):
        for number, member in enumerate(('conversations.json', 'data/conversations-001.json',
                                         'data/conversations_2.json', 'chatgpt-conversations.json',
                                         'data/chatgpt-conversations-001.json', 'chat.html')):
            with ZipFile(self.downloads/f'计组-{number}.zip', 'w') as bundle:
                bundle.writestr('assets/coa-notes.pdf', b'course attachment')
                bundle.writestr(member, b'private unrelated history')
        with closing(sqlite3.connect(':memory:')) as db:
            db.execute('create table seen(course text,hash text,primary key(course,hash))')
            self.assertEqual(collect(self.downloads, self.root, db), 0)
            self.assertFalse((self.root/'inbox').exists())
            self.pack_docs()
            self.assertEqual(collect(self.downloads, self.root, db), 1)
        self.assertEqual(list((self.root/'inbox').iterdir()), [self.root/'inbox'/self.pack.name])

    def test_same_course_short_reference(self):
        resolve=runpy.run_path(str(ROOT/'archive-learning.py'))['settlement_id']
        expected=f'coa--{SID}--settlement'
        for form in (SID,'coa--'+SID,expected):
            self.assertEqual(resolve('coa',form),expected)
        self.assertIsNone(resolve('dsa',expected))

    def test_wrong_path(self):
        key=next(iter(self.docs))
        self.docs['../'+key]=self.docs.pop(key)
        self.pack_docs()
        with self.assertRaisesRegex(ValueError,'路径'):archive(self.root,[self.pack],True)

    def test_plain_note(self):
        add = runpy.run_path(str(ROOT/'archive-learning.py'))['add_note']
        folder=self.root/'计算机组成原理/07-系统总线'
        folder.mkdir(parents=True)
        note=self.tmp/'总线作答.md'
        note.write_text('# 原始回答\n原话与公式 $x$','utf8')
        add(self.root,folder,note,'2026-12-13')
        self.assertFalse(list(folder.iterdir()))
        add(self.root,folder,note,'2026-12-13',True)
        target=store.document(folder,'学习历史')
        before=target.read_bytes()
        self.assertIn(note.read_bytes(),before)
        add(self.root,folder,note,'2026-12-13',True)
        note.write_text('# 追加\n另一次作答','utf8')
        with self.assertRaises(ValueError):
            add(self.root,folder,note,'2026-12-11',True)
        self.assertEqual(before,target.read_bytes())

    def test_chapter_merge(self):
        root = self.tmp/'new'
        folder = root/'计算机组成原理'/self.chapter.name
        folder.mkdir(parents=True)
        shutil.copy(store.document(self.chapter,'知识地图'),folder)
        target = store.document(folder,'学习历史')
        self.pack_docs()
        archive(root,[self.pack])
        self.assertFalse(target.exists())
        archive(root,[self.pack],True)
        original = target.read_bytes()
        self.assertEqual(len(list(store.records(target))),len(self.docs))
        self.assertIn('同内容',archive(root,[self.pack],True))
        key = next(iter(self.docs))
        self.docs[key] += b'changed'
        self.pack_docs()
        with self.assertRaises(ValueError):
            archive(root,[self.pack],True)
        self.assertEqual(original,target.read_bytes())
        self.assertFalse((root/'courses').exists())
        target.write_bytes(original.replace(b'#d002',b'#zzzz'))
        with self.assertRaisesRegex(ValueError,'原始记录'):
            list(store.records(target))

    def test_review(self):
        import fitz  # Test-only dependency, for reopening and reading actual PDFs.
        (self.root/'计算机组成原理'/self.chapter.name).mkdir(parents=True)
        src=self.downloads/'03-运算方法与运算器-复习.md'
        src.write_text('# 移位关系\n\n最高位 → 补位。公式 $2^3=8$。\n','utf8')
        pdf=Path(publish(self.root,'coa',src,apply=True))
        dest=pdf.with_suffix('.md')
        old=self.tmp/'previous.md'
        shutil.copy2(dest,old)
        src.write_text(old.read_text('utf8')+'\n奇数右移涉及取整。\n','utf8')
        with self.assertRaisesRegex(ValueError,'禁止覆盖'):publish(self.root,'coa',src,apply=True)
        self.assertEqual(old.read_bytes(),dest.read_bytes())
        with redirect_stdout(StringIO()):
            publish(self.root,'coa',src,old,True)
        with fitz.open(pdf) as doc:
            text=''.join(page.get_text() for page in doc).replace(' ','')
            self.assertIn('最高位',text)
            self.assertIn('奇数右移',text)
        self.assertEqual(dest.read_bytes(),src.read_bytes())
        dest.unlink()
        before=pdf.read_bytes()
        with self.assertRaises(ValueError):publish(self.root,'coa',src,apply=True)
        self.assertEqual(before,pdf.read_bytes())


if __name__=='__main__':
    unittest.main(verbosity=2)
