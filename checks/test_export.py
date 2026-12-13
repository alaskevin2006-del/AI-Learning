"""Offline diagnostic regressions. All exports are synthetic and temporary."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from inspect_export import inspect, InspectionError


class ExportTrial(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.chat = {
            "conversation_id": "lesson",
            "current_node": "b",
            "mapping": {
                "a": {"parent": None, "message": None},
                "b": {"parent": "a", "message": {
                    "create_time": 1.25, "author": {"role": "user"},
                    "content": {"content_type": "multimodal_text", "parts": [
                        r"题目 \(x^2\)", {"asset_pointer": "images/test.png"}]},
                }},
                "c": {"parent": "a", "message": {"content": {"text": "另一个分支"},
                      "metadata": {"attachments": [{"name": "test.png"}]}}},
            },
        }

    def test_partitioned_account_export(self):
        path = self.folder / "export.zip"
        with ZipFile(path, "w") as z:
            z.writestr("data/chatgpt-conversations-001.json", json.dumps(
                [{"id": "other", "title": "unrelated-private"}]))
            z.writestr("data/chatgpt-conversations-002.json", json.dumps([self.chat]))
            z.writestr("images/test.png", b"test")
        original = path.read_bytes()
        result = inspect(path, "lesson")
        self.assertEqual(result["检测到文本的消息"], 2)
        self.assertEqual(result["带数值时间戳的消息"], 1)
        self.assertEqual(result["检测到公式标记的消息（启发式）"], 1)
        self.assertEqual(result["检测到结构化内容的消息"], 1)
        self.assertEqual(result["分叉父节点数"], 1)
        self.assertEqual(result["当前分支节点数（含空根节点；链不明为 null）"], 2)
        self.assertEqual(result["识别的附件或资源引用次数"], 2)
        self.assertEqual(result["精确路径匹配且可读首字节的引用次数"], 1)
        self.assertNotIn("unrelated-private", str(result))
        self.assertNotIn("另一个分支", str(result))
        self.assertEqual(list(self.folder.iterdir()), [path])
        self.assertEqual(original, path.read_bytes())

    def test_single_json_cycle_and_unknown_assets(self):
        path = self.folder / "single.json"
        self.chat["mapping"]["a"]["parent"] = "b"
        path.write_text(json.dumps(self.chat), encoding="utf-8")
        result = inspect(path, "lesson")
        self.assertIsNone(result["当前分支节点数（含空根节点；链不明为 null）"])
        self.assertIsNone(result["精确路径匹配且可读首字节的引用次数"])

    def test_absent_ambiguous_and_unsupported(self):
        path = self.folder / "sample.json"
        for data in [[], [self.chat, self.chat], {"unexpected": True},
                     [{"id": "lesson", "mapping": {}}]]:
            with self.subTest(data_type=type(data)):
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(InspectionError):
                    inspect(path, "lesson")


if __name__ == "__main__":
    unittest.main()
