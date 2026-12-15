# LC6 Z 字形变换

> 课程原题登记题。题面与参考解分区，题解放在折叠区内，独立训练时不要展开。

## 题号与原题名

- 题号：LC6（LeetCode frontend id `6`）
- 原题名：Z 字形变换
- 难度：Medium（页面未标注，按平台惯例不推断，记为未核验）

## 来源与定位

- 原始 URL：<https://leetcode.cn/problems/zigzag-conversion/>
- 课程定位：B54–60；T p130（六份知识地图「04-串、数组与广义表」原题保留清单）
- 知识地图文件：`数据结构与算法/04-串、数组与广义表/04-串、数组与广义表-知识地图.md`
- 取得通道：WebFetch 公开页面（curl 通道 4 次 TLS 握手失败后补取）
- 发布主体：力扣 LeetCode（leetcode.cn）题库页面；题面为平台官方题目内容。
- 是否付费限定：未核验
- 请求记录：4 次尝试；000(0B)；200(212541B)；000(212541B)；000(212541B)

## 考点与训练用途

完整考点 ID（地图考点表中明确引用本题号的行）：

- `dsa--ch04--m09--k104`（required）；独立验收目标：行号/方向模拟或周期映射，处理单行；分析时间及结果空间；地图来源定位：B54–60; T4.7

登记行关联模块：`dsa--ch04--m05`、`dsa--ch04--m09`

训练用途（地图登记说明）：行号模拟

> 地图原文明确「尚未建立正式的逐考点—逐题多对多映射，须在选题阶段按每行独立验收目标核实，不能把同模块全部考点视为已覆盖」。故此处不虚构更多考点 ID；示范／无提示巩固／变式迁移三层次的判定依赖缺失的双向索引清单，本轮标记为未评定。

## 题目描述

将一个给定字符串 `s` 根据给定的行数 `numRows`，以从上往下、从左到右进行 Z 字形排列。

比如输入字符串为 `"PAYPALISHIRING"` 行数为 `3` 时，排列如下：

```
P   A   H   N
A P L S I I G
Y   I   R
```

之后，你的输出需要从左往右逐行读取，产生出一个新的字符串，比如：`"PAHNAPLSIIGYIR"`。

请你实现这个将字符串进行指定行数变换的函数：

```
string convert(string s, int numRows);
```

## 输入输出 / 接口


`string convert(string s, int numRows);`（页面题面给出的函数原型）

## 示例

**示例 1**

```
输入：s = "PAYPALISHIRING", numRows = 3
输出："PAHNAPLSIIGYIR"
```

**示例 2**

```
输入：s = "PAYPALISHIRING", numRows = 4
输出："PINALSIGYAHRPI"
解释：
P     I    N
A   L S  I G
Y A   H R
P     I
```

**示例 3**

```
输入：s = "A", numRows = 1
输出："A"
```

## 数据范围 / 约束

- `1 <= s.length <= 1000`
- `s` 由英文字母（小写和大写）、`','` 和 `'.'` 组成
- `1 <= numRows <= 1000`

结构化字段状态：未取得 metaData / codeSnippets / exampleTestcases / envInfo

<details>
<summary>参考题解区（独立训练完成后再展开；已收录 1 篇力扣官方题解全文）</summary>

### 官方题解核验结果

- 取回通道：leetcode.cn 公开 GraphQL `questionSolutionArticles`（题解列表，按发布主体筛选）→ `solutionArticle(slug)`（单篇全文）；未登录、未绕过付费／反爬，公开页面自身使用的数据接口。
- 发布主体核验：逐篇核对 `author.username == LeetCode-Solution` 且 `author.profile.realName == 力扣官方题解`，即力扣平台官方账号，符合「只有平台官方明确发布才标官方」的要求。
- 结论：**已取得 1 篇可核验的官方题解全文**，原样收录于下文；不改写、不冒充、不掺入第三方或 AI 题解。
- 题解列表入口：<https://leetcode.cn/problems/zigzag-conversion/solutions/> —— 为 solutions 聚合页，**不等于官方题解**；其中含平台用户投稿与第三方作者内容，发布主体需逐条核验。
- 英文 Editorial 入口：<https://leetcode.com/problems/zigzag-conversion/editorial/> —— 交接材料记录英文 Editorial 页面「仅标题匹配」；本轮未核验正文与发布主体，未绕过登录／Premium，不作为已下载题解。
- 可靠第三方原文入口：本轮未逐条核验第三方题解作者与出处，不列具体条目。
- 本轮题解列表实际状态：`official-fulltext`；列表返回总数 6449；已翻页 1 页（每页 20）。

### 解法 / 参考代码 / 复杂度

- 解法：官方题解全文原样收录（见下节），本轮不编写、不改写、不推断解法说明。
- 参考代码：官方题解全文内含多语言代码块，原样保留；未独立改写，未额外生成 C++17 实现。
- 时间/空间复杂度：官方原文含复杂度／O(...) 表述，随全文原样保留。
- 编译/样例/边界测试：未执行；本地通过与实际在线 AC 均未声称。

### 官方题解全文（力扣官方题解，原样收录）

#### 1. Z 字形变换

- 原文链接：<https://leetcode.cn/problems/zigzag-conversion/solutions/lfgH9r/>
- 作者：力扣官方题解（`LeetCode-Solution`），平台官方账号，已核验
- 原文内容 SHA-256：`ba2936c8d84c1dfe5494e68dec1479c1ab6332eb3afd8254c6fdac25f92dceec`；字符数 13541
- 内嵌媒体引用：0 处（图片／视频资源以原文引用形式保留，媒体文件本轮未下载）

#### 方法一：利用二维矩阵模拟

设 $n$ 为字符串 $s$ 的长度，$r=\textit{numRows}$。对于 $r=1$（只有一行）或者 $r\ge n$（只有一列）的情况，答案与 $s$ 相同，我们可以直接返回 $s$。对于其余情况，考虑创建一个二维矩阵，然后在矩阵上按 Z 字形填写字符串 $s$，最后逐行扫描矩阵中的非空字符，组成答案。

根据题意，当我们在矩阵上填写字符时，会向下填写 $r$ 个字符，然后向右上继续填写 $r-2$ 个字符，最后回到第一行，因此 Z 字形变换的周期 $t=r+r-2=2r-2$，每个周期会占用矩阵上的 $1+r-2=r-1$ 列。

因此我们有 $\Big\lceil\dfrac{n}{t}\Big\rceil$ 个周期（最后一个周期视作完整周期），乘上每个周期的列数，得到矩阵的列数 $c=\Big\lceil\dfrac{n}{t}\Big\rceil\cdot(r-1)$。

创建一个 $r$ 行 $c$ 列的矩阵，然后遍历字符串 $s$ 并按 Z 字形填写。具体来说，设当前填写的位置为 $(x,y)$，即矩阵的 $x$ 行 $y$ 列。初始 $(x,y)=(0,0)$，即矩阵左上角。若当前字符下标 $i$ 满足 $i\bmod t<r-1$，则向下移动，否则向右上移动。

填写完成后，逐行扫描矩阵中的非空字符，组成答案。

```Python [sol1-Python3]
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n, r = len(s), numRows
        if r == 1 or r >= n:
            return s
        t = r * 2 - 2
        c = (n + t - 1) // t * (r - 1)
        mat = [[''] * c for _ in range(r)]
        x, y = 0, 0
        for i, ch in enumerate(s):
            mat[x][y] = ch
            if i % t < r - 1:
                x += 1  # 向下移动
            else:
                x -= 1
                y += 1  # 向右上移动
        return ''.join(ch for row in mat for ch in row if ch)
```

```C++ [sol1-C++]
class Solution {
public:
    string convert(string s, int numRows) {
        int n = s.length(), r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        int t = r * 2 - 2;
        int c = (n + t - 1) / t * (r - 1);
        vector<string> mat(r, string(c, 0));
        for (int i = 0, x = 0, y = 0; i < n; ++i) {
            mat[x][y] = s[i];
            if (i % t < r - 1) {
                ++x; // 向下移动
            } else {
                --x;
                ++y; // 向右上移动
            }
        }
        string ans;
        for (auto &row : mat) {
            for (char ch : row) {
                if (ch) {
                    ans += ch;
                }
            }
        }
        return ans;
    }
};
```

```Java [sol1-Java]
class Solution {
    public String convert(String s, int numRows) {
        int n = s.length(), r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        int t = r * 2 - 2;
        int c = (n + t - 1) / t * (r - 1);
        char[][] mat = new char[r][c];
        for (int i = 0, x = 0, y = 0; i < n; ++i) {
            mat[x][y] = s.charAt(i);
            if (i % t < r - 1) {
                ++x; // 向下移动
            } else {
                --x;
                ++y; // 向右上移动
            }
        }
        StringBuffer ans = new StringBuffer();
        for (char[] row : mat) {
            for (char ch : row) {
                if (ch != 0) {
                    ans.append(ch);
                }
            }
        }
        return ans.toString();
    }
}
```

```C# [sol1-C#]
public class Solution {
    public string Convert(string s, int numRows) {
        int n = s.Length, r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        int t = r * 2 - 2;
        int c = (n + t - 1) / t * (r - 1);
        char[][] mat = new char[r][];
        for (int i = 0; i < r; ++i) {
            mat[i] = new char[c];
        }
        for (int i = 0, x = 0, y = 0; i < n; ++i) {
            mat[x][y] = s[i];
            if (i % t < r - 1) {
                ++x; // 向下移动
            } else {
                --x;
                ++y; // 向右上移动
            }
        }
        StringBuilder ans = new StringBuilder();
        foreach (char[] row in mat) {
            foreach (char ch in row) {
                if (ch != 0) {
                    ans.Append(ch);
                }
            }
        }
        return ans.ToString();
    }
}
```

```go [sol1-Golang]
func convert(s string, numRows int) string {
    n, r := len(s), numRows
    if r == 1 || r >= n {
        return s
    }
    t := r*2 - 2
    c := (n + t - 1) / t * (r - 1)
    mat := make([][]byte, r)
    for i := range mat {
        mat[i] = make([]byte, c)
    }
    x, y := 0, 0
    for i, ch := range s {
        mat[x][y] = byte(ch)
        if i%t < r-1 {
            x++ // 向下移动
        } else {
            x--
            y++ // 向右上移动
        }
    }
    ans := make([]byte, 0, n)
    for _, row := range mat {
        for _, ch := range row {
            if ch > 0 {
                ans = append(ans, ch)
            }
        }
    }
    return string(ans)
}
```

```C [sol1-C]
char * convert(char * s, int numRows){
    int n = strlen(s), r = numRows;
    if (r == 1 || r >= n) {
        return s;
    }
    int t = r * 2 - 2;
    int c = (n + t - 1) / t * (r - 1);
    char ** mat = (char **)malloc(sizeof(char *) * r);
    for (int i = 0; i < r; i++) {
        mat[i] = (char *)malloc(sizeof(char) * c); 
        memset(mat[i], 0, sizeof(char) * c);                       
    }
    for (int i = 0, x = 0, y = 0; i < n; ++i) {
        mat[x][y] = s[i];
        if (i % t < r - 1) {
            ++x; // 向下移动
        } else {
            --x;
            ++y; // 向右上移动
        }
    }
    int pos = 0;
    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) {
            if(mat[i][j]) {
                s[pos++] = mat[i][j];
            }
        }
        free(mat[i]);
    }
    free(mat);
    return s;
}
```

```JavaScript [sol1-JavaScript]
var convert = function(s, numRows) {
    const n = s.length, r = numRows;
    if (r === 1 || r >= n) {
        return s;
    }
    const t = r * 2 - 2;
    const c = Math.floor((n + t - 1) / t) * (r - 1);
    const mat = new Array(r).fill(0).map(() => new Array(c).fill(0));
    for (let i = 0, x = 0, y = 0; i < n; ++i) {
        mat[x][y] = s[i];
        if (i % t < r - 1) {
            ++x; // 向下移动
        } else {
            --x;
            ++y; // 向右上移动
        }
    }
    const ans = [];
    for (const row of mat) {
        for (const ch of row) {
            if (ch !== 0) {
                ans.push(ch);
            }
        }
    }
    return ans.join('');
};
```

**复杂度分析**

- 时间复杂度：$O(r\cdot n)$，其中 $r=\textit{numRows}$，$n$ 为字符串 $s$ 的长度。时间主要消耗在矩阵的创建和遍历上，矩阵的行数为 $r$，列数可以视为 $O(n)$。

- 空间复杂度：$O(r\cdot n)$。矩阵需要 $O(r\cdot n)$ 的空间。

#### 方法二：压缩矩阵空间

方法一中的矩阵有大量的空间没有被使用，能否优化呢？

注意到每次往矩阵的某一行添加字符时，都会添加到该行上一个字符的右侧，且最后组成答案时只会用到每行的非空字符。因此我们可以将矩阵的每行初始化为一个空列表，每次向某一行添加字符时，添加到该行的列表末尾即可。

```Python [sol2-Python3]
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        r = numRows
        if r == 1 or r >= len(s):
            return s
        mat = [[] for _ in range(r)]
        t, x = r * 2 - 2, 0
        for i, ch in enumerate(s):
            mat[x].append(ch)
            x += 1 if i % t < r - 1 else -1
        return ''.join(chain(*mat))
```

```C++ [sol2-C++]
class Solution {
public:
    string convert(string s, int numRows) {
        int n = s.length(), r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        vector<string> mat(r);
        for (int i = 0, x = 0, t = r * 2 - 2; i < n; ++i) {
            mat[x] += s[i];
            i % t < r - 1 ? ++x : --x;
        }
        string ans;
        for (auto &row : mat) {
            ans += row;
        }
        return ans;
    }
};
```

```Java [sol2-Java]
class Solution {
    public String convert(String s, int numRows) {
        int n = s.length(), r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        StringBuffer[] mat = new StringBuffer[r];
        for (int i = 0; i < r; ++i) {
            mat[i] = new StringBuffer();
        }
        for (int i = 0, x = 0, t = r * 2 - 2; i < n; ++i) {
            mat[x].append(s.charAt(i));
            if (i % t < r - 1) {
                ++x;
            } else {
                --x;
            }
        }
        StringBuffer ans = new StringBuffer();
        for (StringBuffer row : mat) {
            ans.append(row);
        }
        return ans.toString();
    }
}
```

```C# [sol2-C#]
public class Solution {
    public string Convert(string s, int numRows) {
        int n = s.Length, r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        StringBuilder[] mat = new StringBuilder[r];
        for (int i = 0; i < r; ++i) {
            mat[i] = new StringBuilder();
        }
        for (int i = 0, x = 0, t = r * 2 - 2; i < n; ++i) {
            mat[x].Append(s[i]);
            if (i % t < r - 1) {
                ++x;
            } else {
                --x;
            }
        }
        StringBuilder ans = new StringBuilder();
        foreach (StringBuilder row in mat) {
            ans.Append(row);
        }
        return ans.ToString();
    }
}
```

```go [sol2-Golang]
func convert(s string, numRows int) string {
    r := numRows
    if r == 1 || r >= len(s) {
        return s
    }
    mat := make([][]byte, r)
    t, x := r*2-2, 0
    for i, ch := range s {
        mat[x] = append(mat[x], byte(ch))
        if i%t < r-1 {
            x++
        } else {
            x--
        }
    }
    return string(bytes.Join(mat, nil))
}
```

```C [sol2-C]
char * convert(char * s, int numRows){
    int n = strlen(s), r = numRows;
    if (r == 1 || r >= n) {
        return s;
    }
    char ** mat = (char **)malloc(sizeof(char *) * r);
    int * columSize = (int *)malloc(sizeof(int) * numRows);
    memset(columSize, 0, sizeof(int) * numRows);
    for (int i = 0; i < r; i++) {
        mat[i] = (char *)malloc(sizeof(char) * (n + 1)); 
        memset(mat[i], 0, sizeof(char) * (n + 1));                       
    }
    for (int i = 0, x = 0, t = r * 2 - 2; i < n; ++i) {
        mat[x][columSize[x]++] = s[i];
        i % t < r - 1 ? ++x : --x;
    }
    int pos = 0;
    for (int i = 0; i < r; i++) {
        for (int j = 0; j < columSize[i]; j++) {
            s[pos++] = mat[i][j];
        }
        free(mat[i]);
    }
    free(columSize);
    free(mat);
    return s;
}
```

```JavaScript [sol2-JavaScript]
var convert = function(s, numRows) {
    const n = s.length, r = numRows;
    if (r === 1 || r >= n) {
        return s;
    }
    const mat = new Array(r).fill(0);
    for (let i = 0; i < r; ++i) {
        mat[i] = [];
    }
    for (let i = 0, x = 0, t = r * 2 - 2; i < n; ++i) {
        mat[x].push(s[i]);
        if (i % t < r - 1) {
            ++x;
        } else {
            --x;
        }
    }
    const ans = [];
    for (const row of mat) {
        ans.push(row.join(''));
    }
    return ans.join('');
};
```

**复杂度分析**

- 时间复杂度：$O(n)$。

- 空间复杂度：$O(n)$。压缩后的矩阵需要 $O(n)$ 的空间。


#### 方法三：直接构造

我们来研究方法一中矩阵的每个非空字符会对应到 $s$ 的哪个下标（记作 $\textit{idx}$），从而直接构造出答案。

由于 Z 字形变换的周期为 $t=2r-2$，因此对于矩阵第一行的非空字符，其对应的 $\textit{idx}$ 均为 $t$ 的倍数，即 $\textit{idx}\equiv 0\pmod t$；同理，对于矩阵最后一行的非空字符，应满足 $\textit{idx}\equiv r-1\pmod t$。

对于矩阵的其余行（行号设为 $i$），每个周期内有两个字符，第一个字符满足 $\textit{idx}\equiv i\pmod t$，第二个字符满足 $\textit{idx}\equiv t-i\pmod t$。

```Python [sol3-Python3]
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n, r = len(s), numRows
        if r == 1 or r >= n:
            return s
        t = r * 2 - 2
        ans = []
        for i in range(r):  # 枚举矩阵的行
            for j in range(0, n - i, t):  # 枚举每个周期的起始下标
                ans.append(s[j + i])  # 当前周期的第一个字符
                if 0 < i < r - 1 and j + t - i < n:
                    ans.append(s[j + t - i])  # 当前周期的第二个字符
        return ''.join(ans)
```

```C++ [sol3-C++]
class Solution {
public:
    string convert(string s, int numRows) {
        int n = s.length(), r = numRows;
        if (r == 1 || r >= n) {
            return s;
        }
        string ans;
        int t = r * 2 - 2;
        for (int i = 0; i < r; ++i) { // 枚举矩阵的行
            for (int j = 0; j + i < n; j += t) { // 枚举每个周期的起始下标
                ans += s[j + i]; // 当前周期的第一个字符
                if (0 < i && i < r - 1 && j + t - i < n) {
                    ans += s[j + t - i]; // 当前周期的第二个字符
                }
            }
        }
        return ans;
    }
};
```

```go [sol3-Golang]
func convert(s string, numRows int) string {
    n, r := len(s), numRows
    if r == 1 || r >= n {
        return s
    }
    t := r*2 - 2
    ans := make([]byte, 0, n)
    for i := 0; i < r; i++ { // 枚举矩阵的行
        for j := 0; j+i < n; j += t { // 枚举每个周期的起始下标
            ans = append(ans, s[j+i]) // 当前周期的第一个字符
            if 0 < i && i < r-1 && j+t-i < n {
                ans = append(ans, s[j+t-i]) // 当前周期的第二个字符
            }
        }
    }
    return string(ans)
}
```

```C [sol3-C]
char * convert(char * s, int numRows){
    int n = strlen(s), r = numRows;
    if (r == 1 || r >= n) {
        return s;
    }
    int t = r * 2 - 2;
    char * ans = (char *)malloc(sizeof(char) * (n + 1));
    int pos = 0;
    for (int i = 0; i < r; ++i) { // 枚举矩阵的行
        for (int j = 0; j + i < n; j += t) { // 枚举每个周期的起始下标
            ans[pos++] = s[j + i]; // 当前周期的第一个字符
            if (0 < i && i < r - 1 && j + t - i < n) {
                ans[pos++] = s[j + t - i]; // 当前周期的第二个字符
            }
        }
    }
    ans[pos] = '\0';
    return ans;
}
```

```JavaScript [sol3-JavaScript]
var convert = function(s, numRows) {
    const n = s.length, r = numRows;
    if (r === 1 || r >= n) {
        return s;
    }
    const t = r * 2 - 2;
    const ans = [];
    for (let i = 0; i < r; i++) { // 枚举矩阵的行
        for (let j = 0; j < n - i; j += t) { // 枚举每个周期的起始下标
            ans.push(s[j + i]); // 当前周期的第一个字符
            if (0 < i && i < r - 1 && j + t - i < n) {
                ans.push(s[j + t - i]); // 当前周期的第二个字符
            }
        }
    }
    return ans.join('');
};
```

**复杂度分析**

- 时间复杂度：$O(n)$，其中 $n$ 为字符串 $s$ 的长度。$s$ 中的每个字符仅会被访问一次，因此时间复杂度为 $O(n)$。

- 空间复杂度：$O(1)$。返回值不计入空间复杂度。

### 验收状态

- 题面：已取得文本题面（备用通道，结构化字段缺失）
- 官方题解：已取得全文 1 篇（official-fulltext）
- 下载状态：题面 成功；官方题解 成功
- 覆盖层次（典型示范／无提示巩固／变式迁移）：未评定，待 GPT 用双向索引清单核定。

</details>
