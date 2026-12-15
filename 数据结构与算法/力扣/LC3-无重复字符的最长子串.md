# LC3 无重复字符的最长子串

> 课程原题登记题。题面与参考解分区，题解放在折叠区内，独立训练时不要展开。

## 题号与原题名

- 题号：LC3（LeetCode frontend id `3`）
- 原题名：无重复字符的最长子串（英文原题名：Longest Substring Without Repeating Characters）
- 难度：Medium

## 来源与定位

- 原始 URL：<https://leetcode.cn/problems/longest-substring-without-repeating-characters/>
- 课程定位：B45–53；T p129（六份知识地图「04-串、数组与广义表」原题保留清单）
- 知识地图文件：`数据结构与算法/04-串、数组与广义表/04-串、数组与广义表-知识地图.md`
- 取得通道：未登录公开页面 HTTP GET；从 SSR 内嵌 __NEXT_DATA__.questionDetail 提取官方题面字段
- 发布主体：力扣 LeetCode（leetcode.cn）题库页面；题面为平台官方题目内容。
- 是否付费限定：否
- 请求记录：1 次尝试；200(240126B)

## 考点与训练用途

完整考点 ID（地图考点表中明确引用本题号的行）：

- `dsa--ch04--m09--k103`（required）；独立验收目标：变长窗口、不重复不变量、集合/计数或最后位置；O(n)；地图来源定位：B45–53; T4.7

登记行关联模块：`dsa--ch04--m09`

训练用途（地图登记说明）：滑动窗口

> 地图原文明确「尚未建立正式的逐考点—逐题多对多映射，须在选题阶段按每行独立验收目标核实，不能把同模块全部考点视为已覆盖」。故此处不虚构更多考点 ID；示范／无提示巩固／变式迁移三层次的判定依赖缺失的双向索引清单，本轮标记为未评定。

## 题目描述

给定一个字符串 `s` ，请你找出其中不含有重复字符的 **最长 子串******的长度。





**示例 1:**
```
输入: s = "abcabcbb"
输出: 3
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。注意 "bca" 和 "cab" 也是正确答案。
```


**示例 2:**
```
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。
```


**示例 3:**
```
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
     请注意，你的答案必须是 子串 的长度，"pwke" 是一个子序列，不是子串。
```


**提示：**


- `0 <= s.length <= 10^5`


- `s` 由英文字母、数字、符号和空格组成

## 输入输出 / 接口

官方 `metaData` 接口定义（原样转录）：

```json
{
  "name": "lengthOfLongestSubstring",
  "params": [
    {
      "name": "s",
      "type": "string"
    }
  ],
  "return": {
    "type": "integer"
  }
}
```

官方 C++ 代码模板（**仅接口模板，函数体为空，不是题解、不是参考实现**）：

```cpp
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        
    }
};
```

## 示例

题面内已含示例（见上节「题目描述」），本轮按原文完整保留，未另行拆分或改写。

官方 `exampleTestcases`（评测样例输入，结构化字段）：

```
"abcabcbb"
"bbbbb"
"pwwkew"
```

官方 `sampleTestCase`：

```
"abcabcbb"
```

## 数据范围 / 约束

- `0 <= s.length <= 10^5`


- `s` 由英文字母、数字、符号和空格组成

平台题目标签：哈希表、字符串、滑动窗口

<details>
<summary>参考题解区（独立训练完成后再展开；已收录 1 篇力扣官方题解全文）</summary>

### 官方题解核验结果

- 取回通道：leetcode.cn 公开 GraphQL `questionSolutionArticles`（题解列表，按发布主体筛选）→ `solutionArticle(slug)`（单篇全文）；未登录、未绕过付费／反爬，公开页面自身使用的数据接口。
- 发布主体核验：逐篇核对 `author.username == LeetCode-Solution` 且 `author.profile.realName == 力扣官方题解`，即力扣平台官方账号，符合「只有平台官方明确发布才标官方」的要求。
- 结论：**已取得 1 篇可核验的官方题解全文**，原样收录于下文；不改写、不冒充、不掺入第三方或 AI 题解。
- 题解列表入口：<https://leetcode.cn/problems/longest-substring-without-repeating-characters/solutions/> —— 为 solutions 聚合页，**不等于官方题解**；其中含平台用户投稿与第三方作者内容，发布主体需逐条核验。
- 英文 Editorial 入口：<https://leetcode.com/problems/longest-substring-without-repeating-characters/editorial/> —— 交接材料记录英文 Editorial 页面「仅标题匹配」；本轮未核验正文与发布主体，未绕过登录／Premium，不作为已下载题解。
- 可靠第三方原文入口：本轮未逐条核验第三方题解作者与出处，不列具体条目。
- 本轮题解列表实际状态：`official-fulltext`；列表返回总数 20620；已翻页 1 页（每页 20）。

### 解法 / 参考代码 / 复杂度

- 解法：官方题解全文原样收录（见下节），本轮不编写、不改写、不推断解法说明。
- 参考代码：官方题解全文内含多语言代码块，原样保留；未独立改写，未额外生成 C++17 实现。
- 时间/空间复杂度：官方原文含复杂度／O(...) 表述，随全文原样保留。
- 编译/样例/边界测试：未执行；本地通过与实际在线 AC 均未声称。

### 官方题解全文（力扣官方题解，原样收录）

#### 1. 无重复字符的最长子串

- 原文链接：<https://leetcode.cn/problems/longest-substring-without-repeating-characters/solutions/lK5set/>
- 作者：力扣官方题解（`LeetCode-Solution`），平台官方账号，已核验
- 原文内容 SHA-256：`bf15e43fcdf9e259463c7f1d0be68354bd5f0ed258ac16d9a9363e175ed3d6cf`；字符数 5030
- 内嵌媒体引用：1 处（图片／视频资源以原文引用形式保留，媒体文件本轮未下载）

### 📺 视频题解  
![3. 无重复字符的最长子串_2.mp4](fc6033f3-e9c6-41d7-b660-328fc288d2e2)

### 📖 文字题解
#### 方法一：滑动窗口

**思路和算法**

我们先用一个例子考虑如何在较优的时间复杂度内通过本题。

我们不妨以示例一中的字符串 $\texttt{abcabcbb}$ 为例，找出**从每一个字符开始的，不包含重复字符的最长子串**，那么其中最长的那个字符串即为答案。对于示例一中的字符串，我们列举出这些结果，其中括号中表示选中的字符以及最长的字符串：

- 以 $\texttt{(a)bcabcbb}$ 开始的最长字符串为 $\texttt{(abc)abcbb}$；
- 以 $\texttt{a(b)cabcbb}$ 开始的最长字符串为 $\texttt{a(bca)bcbb}$；
- 以 $\texttt{ab(c)abcbb}$ 开始的最长字符串为 $\texttt{ab(cab)cbb}$；
- 以 $\texttt{abc(a)bcbb}$ 开始的最长字符串为 $\texttt{abc(abc)bb}$；
- 以 $\texttt{abca(b)cbb}$ 开始的最长字符串为 $\texttt{abca(bc)bb}$；
- 以 $\texttt{abcab(c)bb}$ 开始的最长字符串为 $\texttt{abcab(cb)b}$；
- 以 $\texttt{abcabc(b)b}$ 开始的最长字符串为 $\texttt{abcabc(b)b}$；
- 以 $\texttt{abcabcb(b)}$ 开始的最长字符串为 $\texttt{abcabcb(b)}$。

发现了什么？如果我们依次递增地枚举子串的起始位置，那么子串的结束位置也是递增的！这里的原因在于，假设我们选择字符串中的第 $k$ 个字符作为起始位置，并且得到了不包含重复字符的最长子串的结束位置为 $r_k$。那么当我们选择第 $k+1$ 个字符作为起始位置时，首先从 $k+1$ 到 $r_k$ 的字符显然是不重复的，并且由于少了原本的第 $k$ 个字符，我们可以尝试继续增大 $r_k$，直到右侧出现了重复字符为止。

这样一来，我们就可以使用「滑动窗口」来解决这个问题了：

- 我们使用两个指针表示字符串中的某个子串（或窗口）的左右边界，其中左指针代表着上文中「枚举子串的起始位置」，而右指针即为上文中的 $r_k$；

- 在每一步的操作中，我们会将左指针向右移动一格，表示 **我们开始枚举下一个字符作为起始位置**，然后我们可以不断地向右移动右指针，但需要保证这两个指针对应的子串中没有重复的字符。在移动结束后，这个子串就对应着 **以左指针开始的，不包含重复字符的最长子串**。我们记录下这个子串的长度；

- 在枚举结束后，我们找到的最长的子串的长度即为答案。

**判断重复字符**

在上面的流程中，我们还需要使用一种数据结构来判断 **是否有重复的字符**，常用的数据结构为哈希集合（即 `C++` 中的 `std::unordered_set`，`Java` 中的 `HashSet`，`Python` 中的 `set`, `JavaScript` 中的 `Set`）。在左指针向右移动的时候，我们从哈希集合中移除一个字符，在右指针向右移动的时候，我们往哈希集合中添加一个字符。

至此，我们就完美解决了本题。

```C++ [sol1-C++]
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        // 哈希集合，记录每个字符是否出现过
        unordered_set<char> occ;
        int n = s.size();
        // 右指针，初始值为 -1，相当于我们在字符串的左边界的左侧，还没有开始移动
        int rk = -1, ans = 0;
        // 枚举左指针的位置，初始值隐性地表示为 -1
        for (int i = 0; i < n; ++i) {
            if (i != 0) {
                // 左指针向右移动一格，移除一个字符
                occ.erase(s[i - 1]);
            }
            while (rk + 1 < n && !occ.count(s[rk + 1])) {
                // 不断地移动右指针
                occ.insert(s[rk + 1]);
                ++rk;
            }
            // 第 i 到 rk 个字符是一个极长的无重复字符子串
            ans = max(ans, rk - i + 1);
        }
        return ans;
    }
};
```

```Java [sol1-Java]
class Solution {
    public int lengthOfLongestSubstring(String s) {
        // 哈希集合，记录每个字符是否出现过
        Set<Character> occ = new HashSet<Character>();
        int n = s.length();
        // 右指针，初始值为 -1，相当于我们在字符串的左边界的左侧，还没有开始移动
        int rk = -1, ans = 0;
        for (int i = 0; i < n; ++i) {
            if (i != 0) {
                // 左指针向右移动一格，移除一个字符
                occ.remove(s.charAt(i - 1));
            }
            while (rk + 1 < n && !occ.contains(s.charAt(rk + 1))) {
                // 不断地移动右指针
                occ.add(s.charAt(rk + 1));
                ++rk;
            }
            // 第 i 到 rk 个字符是一个极长的无重复字符子串
            ans = Math.max(ans, rk - i + 1);
        }
        return ans;
    }
}
```

```Python [sol1-Python3]
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 哈希集合，记录每个字符是否出现过
        occ = set()
        n = len(s)
        # 右指针，初始值为 -1，相当于我们在字符串的左边界的左侧，还没有开始移动
        rk, ans = -1, 0
        for i in range(n):
            if i != 0:
                # 左指针向右移动一格，移除一个字符
                occ.remove(s[i - 1])
            while rk + 1 < n and s[rk + 1] not in occ:
                # 不断地移动右指针
                occ.add(s[rk + 1])
                rk += 1
            # 第 i 到 rk 个字符是一个极长的无重复字符子串
            ans = max(ans, rk - i + 1)
        return ans
```

```JavaScript [sol1-JavaScript]
var lengthOfLongestSubstring = function(s) {
    // 哈希集合，记录每个字符是否出现过
    const occ = new Set();
    const n = s.length;
    // 右指针，初始值为 -1，相当于我们在字符串的左边界的左侧，还没有开始移动
    let rk = -1, ans = 0;
    for (let i = 0; i < n; ++i) {
        if (i != 0) {
            // 左指针向右移动一格，移除一个字符
            occ.delete(s.charAt(i - 1));
        }
        while (rk + 1 < n && !occ.has(s.charAt(rk + 1))) {
            // 不断地移动右指针
            occ.add(s.charAt(rk + 1));
            ++rk;
        }
        // 第 i 到 rk 个字符是一个极长的无重复字符子串
        ans = Math.max(ans, rk - i + 1);
    }
    return ans;
};
```

```golang [sol1-Golang]
func lengthOfLongestSubstring(s string) int {
    // 哈希集合，记录每个字符是否出现过
    m := map[byte]int{}
    n := len(s)
    // 右指针，初始值为 -1，相当于我们在字符串的左边界的左侧，还没有开始移动
    rk, ans := -1, 0
    for i := 0; i < n; i++ {
        if i != 0 {
            // 左指针向右移动一格，移除一个字符
            delete(m, s[i-1])
        }
        for rk + 1 < n && m[s[rk+1]] == 0 {
            // 不断地移动右指针
            m[s[rk+1]]++
            rk++
        }
        // 第 i 到 rk 个字符是一个极长的无重复字符子串
        ans = max(ans, rk - i + 1)
    }
    return ans
}

func max(x, y int) int {
    if x < y {
        return y
    }
    return x
}
```

**复杂度分析**

- 时间复杂度：$O(N)$，其中 $N$ 是字符串的长度。左指针和右指针分别会遍历整个字符串一次。

- 空间复杂度：$O(|\Sigma|)$，其中 $\Sigma$ 表示字符集（即字符串中可以出现的字符），$|\Sigma|$ 表示字符集的大小。在本题中没有明确说明字符集，因此可以默认为所有 ASCII 码在 $[0, 128)$ 内的字符，即 $|\Sigma| = 128$。我们需要用到哈希集合来存储出现过的字符，而字符最多有 $|\Sigma|$ 个，因此空间复杂度为 $O(|\Sigma|)$。

### 验收状态

- 题面：已取得并核验题号／题名／条件／示例／约束／接口
- 官方题解：已取得全文 1 篇（official-fulltext）
- 下载状态：题面 成功；官方题解 成功
- 覆盖层次（典型示范／无提示巩固／变式迁移）：未评定，待 GPT 用双向索引清单核定。

</details>
