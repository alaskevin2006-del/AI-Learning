# W7-2 KMP算法

> 来源：Matrix《数据结构与算法》作业原题（题面按原文保留，规范化排版）。

## 题目

### 题目描述

实现`kmp.h`文件中的两个函数，来完成kmp算法。其中：

`vector getNext(const string& str);`获取next数组
`int kmp(const string& s, const string& t, vector& next);`返回对于主串s最早匹配成功t的下标（默认下标从零开始，如果没有匹配成功返回-1）


#### 输入样例1

```
abcd 
e
```

#### 输出样例1

```
-1
```

#### 输入样例2

```
abcdaabc
aabc
```

#### 输出样例2

```
4
```

---

## 解题思路

KMP 的关键是**失配时复用已匹配前缀信息**，不必回退主串指针。

这里 `next[i]` 定义为 `str[0..i]` 的最长真前缀与真后缀的公共长度，也称 `LPS/π` 数组。构造与匹配时使用同一规则：不等时回退 `j=next[j-1]`，相等时 `j++`。匹配到整个模式串就返回起始位置。

提交时按照原工程的 `kmp.h` 接口，将下方函数实现放到 `kmp.cpp`。

**复杂度分析：**构造 `next` 为 `O(|t|)`；搜索 `O(|s|)`；空间 `O(|t|)`。

## C++17 标准解法

```cpp
#include "kmp.h"

#include <string>
#include <vector>

std::vector<int> getNext(const std::string& str) {
  std::vector<int> next(str.size(), 0);
  int matched = 0;

  for (int i = 1; i < static_cast<int>(str.size()); ++i) {
    while (matched > 0 && str[i] != str[matched]) {
      matched = next[matched - 1];
    }
    if (str[i] == str[matched]) {
      ++matched;
    }
    next[i] = matched;
  }
  return next;
}

int kmp(const std::string& s, const std::string& t, std::vector<int>& next) {
  if (t.empty()) {
    return 0;
  }

  int matched = 0;
  for (int i = 0; i < static_cast<int>(s.size()); ++i) {
    while (matched > 0 && s[i] != t[matched]) {
      matched = next[matched - 1];
    }
    if (s[i] == t[matched]) {
      ++matched;
    }
    if (matched == static_cast<int>(t.size())) {
      return i - matched + 1;
    }
  }
  return -1;
}
```

**实现说明：**本解采用常见的 **LPS/前缀函数** 版本 `next`。若教师测试程序除匹配结果外还检查 `next` 数组的具体数值，需要确认其约定是否为 `next[0]=-1` 的另一种教材版本；两者数值不同但都可用于 KMP。
