"""Inspect one selected ChatGPT conversation locally, without extracting or importing it."""
import argparse
from collections import Counter
from contextlib import nullcontext
import json
import math
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import BadZipFile, ZipFile


# Limit memory use for this optional diagnostic. No extraction and no network I/O.
MAX_JSON = 64 * 1024 * 1024
JSON_MEMBER = re.compile(r"(?:chatgpt[-_])?conversations(?:[-_]?\d+)?\.json", re.I)


class InspectionError(ValueError):
    """A diagnostic safe to display; contains no values from private records."""


def read_document(stream):
    raw = stream.read(MAX_JSON + 1)
    if len(raw) > MAX_JSON:
        raise InspectionError("单个 JSON 超过 64 MiB 核查上限")
    doc = json.loads(raw)
    if isinstance(doc, dict) and "mapping" in doc:
        return [doc]
    if isinstance(doc, dict):
        doc = doc.get("conversations")
    if not isinstance(doc, list):
        raise InspectionError("不支持的会话集合格式")
    return doc


def selected(documents, target):
    result = None
    for doc in documents:
        for item in doc:
            if isinstance(item, dict) and target in (item.get("id"), item.get("conversation_id")):
                if result is not None:
                    raise InspectionError("多个记录匹配同一会话，需核对分片")
                result = item
    if result is None:
        raise InspectionError("未找到指定会话或缺少受支持的会话 JSON")
    return result


def inspect(path, target):
    zipped = path.suffix.lower() == ".zip"
    with (ZipFile(path) if zipped else nullcontext()) as archive:
        def documents():
            if archive is None:
                with path.open("rb") as stream:
                    yield read_document(stream)
            else:
                for member in archive.infolist():
                    if JSON_MEMBER.fullmatch(PurePosixPath(member.filename).name):
                        with archive.open(member) as stream:
                            yield read_document(stream)

        conversation = selected(documents(), target)
        nodes = conversation.get("mapping")
        if not isinstance(nodes, dict) or not nodes or any(not isinstance(v, dict) for v in nodes.values()):
            raise InspectionError("会话缺少可识别的节点图")
        active = set()
        node_id = conversation.get("current_node")
        while isinstance(node_id, str) and node_id in nodes and node_id not in active:
            active.add(node_id)
            node_id = nodes[node_id].get("parent", "__missing_parent__")
        chain_known = bool(active) and node_id is None
        parents = Counter(n["parent"] for n in nodes.values() if isinstance(n.get("parent"), str))
        messages = timestamps = texts = formulas = structured = 0
        roles = Counter()
        refs = []
        for node in nodes.values():
            msg = node.get("message")
            if msg is None:
                continue
            if not isinstance(msg, dict):
                raise InspectionError("不支持的消息节点")
            messages += 1
            role = (msg.get("author") or {}).get("role")
            roles[role if role in ("user", "assistant", "tool", "system") else "other"] += 1
            time = msg.get("create_time")
            timestamps += type(time) in (int, float) and math.isfinite(time)
            content = msg.get("content") or {}
            parts = content.get("parts", [])
            if not isinstance(parts, list):
                raise InspectionError("不支持的消息内容格式")
            strings = [p for p in parts if isinstance(p, str)]
            if isinstance(content.get("text"), str):
                strings.append(content["text"])
            texts += any(strings)
            formulas += any(re.search(r"\\\(|\\\[|\$\$.+?\$\$", s, re.S) for s in strings)
            structured += content.get("content_type") not in ("text", None) or any(isinstance(p, dict) for p in parts)
            for p in parts:
                if isinstance(p, dict) and "asset_pointer" in p:
                    refs.append(p["asset_pointer"])
            for obj in (msg.get("metadata") or {}).get("attachments") or []:
                refs.append(obj.get("path") if isinstance(obj, dict) else None)

        # An exact, unique ZIP path with nonempty bytes is evidence of a packaged file.
        # IDs, display names and external URLs alone cannot establish that association.
        members = Counter(archive.namelist()) if archive else {}
        found = 0
        for ref in refs:
            if isinstance(ref, str) and members.get(ref) == 1:
                with archive.open(ref) as stream:
                    found += bool(stream.read(1))
        return {
            "消息数（含分支与非用户角色）": messages,
            "各角色消息数": dict(roles),
            "带数值时间戳的消息": timestamps,
            "检测到文本的消息": texts,
            "检测到公式标记的消息（启发式）": formulas,
            "检测到结构化内容的消息": structured,
            "分叉父节点数": sum(n > 1 for n in parents.values()),
            "当前分支节点数（含空根节点；链不明为 null）": len(active) if chain_known else None,
            "识别的附件或资源引用次数": len(refs),
            "精确路径匹配且可读首字节的引用次数": found if archive else None,
            "需与网页原件对照": "会话是否完整、时间值是否对应实际发送、附件内容是否一致、公式和图示显示是否正确、交互能否重放",
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="原生导出 ZIP 或 conversations JSON")
    parser.add_argument("conversation_id", help="指定学习会话网址 /c/ 后的 ID")
    args = parser.parse_args()
    try:
        result = inspect(args.file, args.conversation_id)
    except (OSError, ValueError, RuntimeError, BadZipFile, TypeError, AttributeError, RecursionError, OverflowError) as exc:
        # Malformed content and member names may contain private data.
        message = str(exc) if isinstance(exc, InspectionError) else "无法读取或解析导出文件"
        sys.exit(message)
    print(json.dumps(result, ensure_ascii=False, indent=2))
