# LC142 环形链表 II

> 课程原题登记题。题面与参考解分区，题解放在折叠区内，独立训练时不要展开。

## 题号与原题名

- 题号：LC142（LeetCode frontend id `142`）
- 原题名：环形链表 II（英文原题名：Linked List Cycle II）
- 难度：Medium

## 来源与定位

- 原始 URL：<https://leetcode.cn/problems/linked-list-cycle-ii/>
- 课程定位：C62–67；T p54（六份知识地图「02-线性表」原题保留清单）
- 知识地图文件：`数据结构与算法/02-线性表/02-线性表-知识地图.md`
- 取得通道：未登录公开页面 HTTP GET；从 SSR 内嵌 __NEXT_DATA__.questionDetail 提取官方题面字段
- 发布主体：力扣 LeetCode（leetcode.cn）题库页面；题面为平台官方题目内容。
- 是否付费限定：否
- 请求记录：1 次尝试；200(242261B)

## 考点与训练用途

完整考点 ID（地图考点表中明确引用本题号的行）：

- `dsa--ch02--m08--k104`（required）；独立验收目标：判环与定位入口；见 m04；地图来源定位：C62–67; T2.9

登记行关联模块：`dsa--ch02--m04`、`dsa--ch02--m08`

训练用途（地图登记说明）：判环及入口

> 地图原文明确「尚未建立正式的逐考点—逐题多对多映射，须在选题阶段按每行独立验收目标核实，不能把同模块全部考点视为已覆盖」。故此处不虚构更多考点 ID；示范／无提示巩固／变式迁移三层次的判定依赖缺失的双向索引清单，本轮标记为未评定。

## 题目描述

给定一个链表的头节点  `head` ，返回链表开始入环的第一个节点。 *如果链表无环，则返回 `null`。*

如果链表中有某个节点，可以通过连续跟踪 `next` 指针再次到达，则链表中存在环。 为了表示给定链表中的环，评测系统内部使用整数 `pos` 来表示链表尾连接到链表中的位置（**索引从 0 开始**）。如果 `pos` 是 `-1`，则在该链表中没有环。**注意：`pos` 不作为参数进行传递**，仅仅是为了标识链表的实际情况。**不允许修改 **链表。

**示例 1：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.com/uploads/2018/12/07/circularlinkedlist.png)
```
输入：head = [3,2,0,-4], pos = 1
输出：返回索引为 1 的链表节点
解释：链表中有一个环，其尾部连接到第二个节点。
```


**示例 2：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/12/07/circularlinkedlist_test2.png)
```
输入：head = [1,2], pos = 0
输出：返回索引为 0 的链表节点
解释：链表中有一个环，其尾部连接到第一个节点。
```


**示例 3：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2018/12/07/circularlinkedlist_test3.png)
```
输入：head = [1], pos = -1
输出：返回 null
解释：链表中没有环。
```


**提示：**


- 链表中节点的数目范围在范围 `[0, 10^4]` 内


- `-10^5 <= Node.val <= 10^5`


- `pos` 的值为 `-1` 或者链表中的一个有效索引



**进阶：**你是否可以使用 `O(1)` 空间解决此题？

## 输入输出 / 接口

官方 `metaData` 接口定义（原样转录）：

```json
{
  "name": "detectCycle",
  "params": [
    {
      "name": "head",
      "type": "ListNode"
    },
    {
      "name": "pos",
      "type": "integer"
    }
  ],
  "return": {
    "type": "ListNode"
  },
  "languages": [
    "cpp",
    "java",
    "python",
    "c",
    "csharp",
    "javascript",
    "golang",
    "python3",
    "swift",
    "kotlin",
    "php",
    "ruby",
    "scala",
    "typescript"
  ],
  "manual": true
}
```

官方 C++ 代码模板（**仅接口模板，函数体为空，不是题解、不是参考实现**）：

```cpp
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
class Solution {
public:
    ListNode *detectCycle(ListNode *head) {
        
    }
};
```

## 示例

题面内已含示例（见上节「题目描述」），本轮按原文完整保留，未另行拆分或改写。

官方 `exampleTestcases`（评测样例输入，结构化字段）：

```
[3,2,0,-4]
1
[1,2]
0
[1]
-1
```

官方 `sampleTestCase`：

```
[3,2,0,-4]
1
```

## 数据范围 / 约束

- 链表中节点的数目范围在范围 `[0, 10^4]` 内


- `-10^5 <= Node.val <= 10^5`


- `pos` 的值为 `-1` 或者链表中的一个有效索引

平台题目标签：哈希表、链表、双指针、Floyd 判圈算法

<details>
<summary>参考题解区（独立训练完成后再展开；已收录 1 篇力扣官方题解全文）</summary>

### 官方题解核验结果

- 取回通道：leetcode.cn 公开 GraphQL `questionSolutionArticles`（题解列表，按发布主体筛选）→ `solutionArticle(slug)`（单篇全文）；未登录、未绕过付费／反爬，公开页面自身使用的数据接口。
- 发布主体核验：逐篇核对 `author.username == LeetCode-Solution` 且 `author.profile.realName == 力扣官方题解`，即力扣平台官方账号，符合「只有平台官方明确发布才标官方」的要求。
- 结论：**已取得 1 篇可核验的官方题解全文**，原样收录于下文；不改写、不冒充、不掺入第三方或 AI 题解。
- 题解列表入口：<https://leetcode.cn/problems/linked-list-cycle-ii/solutions/> —— 为 solutions 聚合页，**不等于官方题解**；其中含平台用户投稿与第三方作者内容，发布主体需逐条核验。
- 英文 Editorial 入口：<https://leetcode.com/problems/linked-list-cycle-ii/editorial/> —— 交接材料记录英文 Editorial 页面「仅标题匹配」；本轮未核验正文与发布主体，未绕过登录／Premium，不作为已下载题解。
- 可靠第三方原文入口：本轮未逐条核验第三方题解作者与出处，不列具体条目。
- 本轮题解列表实际状态：`official-fulltext`；列表返回总数 6266；已翻页 1 页（每页 20）。

### 解法 / 参考代码 / 复杂度

- 解法：官方题解全文原样收录（见下节），本轮不编写、不改写、不推断解法说明。
- 参考代码：官方题解全文内含多语言代码块，原样保留；未独立改写，未额外生成 C++17 实现。
- 时间/空间复杂度：官方原文含复杂度／O(...) 表述，随全文原样保留。
- 编译/样例/边界测试：未执行；本地通过与实际在线 AC 均未声称。

### 官方题解全文（力扣官方题解，原样收录）

#### 1. 环形链表 II

- 原文链接：<https://leetcode.cn/problems/linked-list-cycle-ii/solutions/sPCUSt/>
- 作者：力扣官方题解（`LeetCode-Solution`），平台官方账号，已核验
- 原文内容 SHA-256：`4ee40584974e65f0db658aef67a970d1ded00acf7e562bb6fb5575c68f248ebf`；字符数 6062
- 内嵌媒体引用：1 处（图片／视频资源以原文引用形式保留，媒体文件本轮未下载）

#### 方法一：哈希表

**思路与算法**

一个非常直观的思路是：我们遍历链表中的每个节点，并将它记录下来；一旦遇到了此前遍历过的节点，就可以判定链表中存在环。借助哈希表可以很方便地实现。

**代码**

```C++ [sol1-C++]
class Solution {
public:
    ListNode *detectCycle(ListNode *head) {
        unordered_set<ListNode *> visited;
        while (head != nullptr) {
            if (visited.count(head)) {
                return head;
            }
            visited.insert(head);
            head = head->next;
        }
        return nullptr;
    }
};
```

```Java [sol1-Java]
public class Solution {
    public ListNode detectCycle(ListNode head) {
        ListNode pos = head;
        Set<ListNode> visited = new HashSet<ListNode>();
        while (pos != null) {
            if (visited.contains(pos)) {
                return pos;
            } else {
                visited.add(pos);
            }
            pos = pos.next;
        }
        return null;
    }
}
```

```C [sol1-C]
struct hashTable {
    struct ListNode* key;
    UT_hash_handle hh;
};

struct hashTable* hashtable;

struct hashTable* find(struct ListNode* ikey) {
    struct hashTable* tmp;
    HASH_FIND_PTR(hashtable, &ikey, tmp);
    return tmp;
}

void insert(struct ListNode* ikey) {
    struct hashTable* tmp = malloc(sizeof(struct hashTable));
    tmp->key = ikey;
    HASH_ADD_PTR(hashtable, key, tmp);
}

struct ListNode* detectCycle(struct ListNode* head) {
    hashtable = NULL;
    while (head != NULL) {
        if (find(head) != NULL) {
            return head;
        }
        insert(head);
        head = head->next;
    }
    return false;
}
```

```JavaScript [sol1-JavaScript]
var detectCycle = function(head) {
    const visited = new Set();
    while (head !== null) {
        if (visited.has(head)) {
            return head;
        }
        visited.add(head);
        head = head.next;
    }
    return null;
};
```

```Golang [sol1-Golang]
func detectCycle(head *ListNode) *ListNode {
    seen := map[*ListNode]struct{}{}
    for head != nil {
        if _, ok := seen[head]; ok {
            return head
        }
        seen[head] = struct{}{}
        head = head.Next
    }
    return nil
}
```

**复杂度分析**

- 时间复杂度：$O(N)$，其中 $N$ 为链表中节点的数目。我们恰好需要访问链表中的每一个节点。

- 空间复杂度：$O(N)$，其中 $N$ 为链表中节点的数目。我们需要将链表中的每个节点都保存在哈希表当中。


#### 方法二：快慢指针 

**思路与算法**

我们使用两个指针，$\textit{fast}$ 与 $\textit{slow}$。它们起始都位于链表的头部。随后，$\textit{slow}$ 指针每次向后移动一个位置，而 $\textit{fast}$ 指针向后移动两个位置。如果链表中存在环，则 $\textit{fast}$ 指针最终将再次与 $\textit{slow}$ 指针在环中相遇。

如下图所示，设链表中环外部分的长度为 $a$。$\textit{slow}$ 指针进入环后，又走了 $b$ 的距离与 $\textit{fast}$ 相遇。此时，$\textit{fast}$ 指针已经走完了环的 $n$ 圈，因此它走过的总距离为 $a+n(b+c)+b=a+(n+1)b+nc$。

![fig1](https://assets.leetcode.cn/solution-static/142/142_fig1.png){:width="80%"}


根据题意，任意时刻，$\textit{fast}$ 指针走过的距离都为 $\textit{slow}$ 指针的 $2$ 倍。因此，我们有

$$
a+(n+1)b+nc=2(a+b) \implies a=c+(n-1)(b+c)
$$

有了 $a=c+(n-1)(b+c)$ 的等量关系，我们会发现：从相遇点到入环点的距离加上 $n-1$ 圈的环长，恰好等于从链表头部到入环点的距离。

因此，当发现 $\textit{slow}$ 与 $\textit{fast}$ 相遇时，我们再额外使用一个指针 $\textit{ptr}$。起始，它指向链表头部；随后，它和 $\textit{slow}$ 每次向后移动一个位置。最终，它们会在入环点相遇。

**代码**

```C++ [sol2-C++]
class Solution {
public:
    ListNode *detectCycle(ListNode *head) {
        ListNode *slow = head, *fast = head;
        while (fast != nullptr) {
            slow = slow->next;
            if (fast->next == nullptr) {
                return nullptr;
            }
            fast = fast->next->next;
            if (fast == slow) {
                ListNode *ptr = head;
                while (ptr != slow) {
                    ptr = ptr->next;
                    slow = slow->next;
                }
                return ptr;
            }
        }
        return nullptr;
    }
};
```

```Java [sol2-Java]
public class Solution {
    public ListNode detectCycle(ListNode head) {
        if (head == null) {
            return null;
        }
        ListNode slow = head, fast = head;
        while (fast != null) {
            slow = slow.next;
            if (fast.next != null) {
                fast = fast.next.next;
            } else {
                return null;
            }
            if (fast == slow) {
                ListNode ptr = head;
                while (ptr != slow) {
                    ptr = ptr.next;
                    slow = slow.next;
                }
                return ptr;
            }
        }
        return null;
    }
}
```

```C [sol2-C]
struct ListNode* detectCycle(struct ListNode* head) {
    struct ListNode *slow = head, *fast = head;
    while (fast != NULL) {
        slow = slow->next;
        if (fast->next == NULL) {
            return NULL;
        }
        fast = fast->next->next;
        if (fast == slow) {
            struct ListNode* ptr = head;
            while (ptr != slow) {
                ptr = ptr->next;
                slow = slow->next;
            }
            return ptr;
        }
    }
    return NULL;
}
```

```JavaScript [sol2-JavaScript]
var detectCycle = function(head) {
    if (head === null) {
        return null;
    }
    let slow = head, fast = head;
    while (fast !== null) {
        slow = slow.next;
        if (fast.next !== null) {
            fast = fast.next.next;
        } else {
            return null;
        }
        if (fast === slow) {
            let ptr = head;
            while (ptr !== slow) {
                ptr = ptr.next;
                slow = slow.next;
            }
            return ptr;
        }
    }
    return null;
};
```

```Golang [sol2-Golang]
func detectCycle(head *ListNode) *ListNode {
    slow, fast := head, head
    for fast != nil {
        slow = slow.Next
        if fast.Next == nil {
            return nil
        }
        fast = fast.Next.Next
        if fast == slow {
            p := head
            for p != slow {
                p = p.Next
                slow = slow.Next
            }
            return p
        }
    }
    return nil
}
```

**复杂度分析**

- 时间复杂度：$O(N)$，其中 $N$ 为链表中节点的数目。在最初判断快慢指针是否相遇时，$\textit{slow}$ 指针走过的距离不会超过链表的总长度；随后寻找入环点时，走过的距离也不会超过链表的总长度。因此，总的执行时间为 $O(N)+O(N)=O(N)$。

- 空间复杂度：$O(1)$。我们只使用了 $\textit{slow}, \textit{fast}, \textit{ptr}$ 三个指针。

### 验收状态

- 题面：已取得并核验题号／题名／条件／示例／约束／接口
- 官方题解：已取得全文 1 篇（official-fulltext）
- 下载状态：题面 成功；官方题解 成功
- 覆盖层次（典型示范／无提示巩固／变式迁移）：未评定，待 GPT 用双向索引清单核定。

</details>
