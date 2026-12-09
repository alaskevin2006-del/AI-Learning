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
        shutil.copy(ROOT/'courses/coa/coa--index.md', self.course)
        shutil.copytree(ROOT/'courses/coa/units/ch03', self.course/'units/ch03')
        self.downloads = self.tmp/'downloads'
        self.downloads.mkdir()
        original = ROOT/'courses/coa/sessions'/SID
        self.docs = {p.relative_to(ROOT).as_posix():p.read_bytes() for p in original.glob('*.md')}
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
        course=ROOT/'courses/biochemical-computing'
        self.docs={p.relative_to(ROOT).as_posix():p.read_bytes() for p in course.rglob('*.md')}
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

    def test_review(self):
        import fitz  # Test-only dependency, for reopening and reading actual PDFs.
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
