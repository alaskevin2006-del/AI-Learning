---
schema_version: 1
id: coa--ch02--m07--s20261203-de47fc--cognition
type: cognition
course_id: coa
unit_id: ch02
session_id: s20261203-de47fc
created_at: '2026-12-03'
map_revision: 1
title: 第二章 M07 认知问题
module_id: m07
---

# M07 认知问题

用户原话见对话文件；下列为AI分析。所有实际证据日期为2026-12-03。

## q001

- ID：coa--ch02--m07--q001
- 关联：coa--ch02--m07--k001
- 类型：ASCII起点及进制表达
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d002；coa--ch02--m07--s20261203-de47fc--dialogue#d008
- 校准及复验：首轮忘大小写；第二轮误用十进制；末轮三个十六进制起点正确。

## q002

- ID：coa--ch02--m07--q002
- 关联：coa--ch02--m07--k002
- 类型：输入码与字形码分类混淆
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d002；coa--ch02--m07--s20261203-de47fc--dialogue#d008
- 校准及复验：流水码、音码、形码分类独立正确；具体输入法实现为非必学补充。

## q003

- ID：coa--ch02--m07--q003
- 关联：coa--ch02--m07--k003
- 类型：区位码进制约定
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d008；coa--ch02--m07--s20261203-de47fc--dialogue#d011
- 校准及复验：将5448假设为十六进制；3245正确按十进制坐标转换。

## q004

- ID：coa--ch02--m07--q004
- 关联：coa--ch02--m07--k004
- 类型：两次偏移与字节流歧义
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d002；coa--ch02--m07--s20261203-de47fc--dialogue#d008
- 校准及复验：第一次避开控制字符和空格、第二次区分ASCII，独立解释正确。早期教学遗漏编码类型前提，非学习者错误；历史选型不作事实断言。

## q005

- ID：coa--ch02--m07--q005
- 关联：coa--ch02--m07--k005
- 类型：国标转机内码偏移计算
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d005；coa--ch02--m07--s20261203-de47fc--dialogue#d011
- 校准及复验：曾加08H而非80H；新题计算正确。

## q006

- ID：coa--ch02--m07--q006
- 关联：coa--ch02--m07--k005
- 类型：全角与半角区别
- 状态：awaiting-retest
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d005；coa--ch02--m07--s20261203-de47fc--dialogue#d008
- 校准及复验：已独立指出机内码不同，字节数与宽度未独立完整复述。

## q007

- ID：coa--ch02--m07--q007
- 关联：coa--ch02--m07--k006
- 类型：字符与字体映射
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d002；coa--ch02--m07--s20261203-de47fc--dialogue#d005
- 校准及复验：独立理解字符身份与字形分工；仅像素逆映射不保证唯一，后者为补充。

## q008

- ID：coa--ch02--m07--q008
- 关联：coa--ch02--m07--k007
- 类型：矢量重新采样
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d005；coa--ch02--m07--s20261203-de47fc--dialogue#d008
- 校准及复验：用户独立解释点阵放大旧像素、矢量重新计算。

## q009

- ID：coa--ch02--m07--q009
- 关联：coa--ch02--m07--k007
- 类型：点阵容量计算
- 状态：resolved
- 首次/最近证据：coa--ch02--m07--s20261203-de47fc--dialogue#d008；coa--ch02--m07--s20261203-de47fc--dialogue#d011
- 校准及复验：2^18误作4096个32×32的容量；8192个16×16正确为2^18 B。

## 学习者疑问与感悟

完整疑问见 coa--ch02--m07--s20261203-de47fc--dialogue#d002、coa--ch02--m07--s20261203-de47fc--dialogue#d005、coa--ch02--m07--s20261203-de47fc--dialogue#d008；感悟均为“无”。
