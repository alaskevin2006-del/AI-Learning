# LC25 K 个一组翻转链表

> 课程原题登记题。题面与参考解分区，题解放在折叠区内，独立训练时不要展开。

## 题号与原题名

- 题号：LC25（LeetCode frontend id `25`）
- 原题名：K 个一组翻转链表（英文原题名：Reverse Nodes in k-Group）
- 难度：Hard

## 来源与定位

- 原始 URL：<https://leetcode.cn/problems/reverse-nodes-in-k-group/>
- 课程定位：C68–74；T p56（六份知识地图「02-线性表」原题保留清单）
- 知识地图文件：`数据结构与算法/02-线性表/02-线性表-知识地图.md`
- 取得通道：未登录公开页面 HTTP GET；从 SSR 内嵌 __NEXT_DATA__.questionDetail 提取官方题面字段
- 发布主体：力扣 LeetCode（leetcode.cn）题库页面；题面为平台官方题目内容。
- 是否付费限定：否
- 请求记录：1 次尝试；200(242198B)

## 考点与训练用途

完整考点 ID（地图考点表中明确引用本题号的行）：

- `dsa--ch02--m08--k105`（required）；独立验收目标：先确认组长度，翻转、接回和推进；见 m03；地图来源定位：C68–74; T2.9

登记行关联模块：`dsa--ch02--m03`、`dsa--ch02--m08`

训练用途（地图登记说明）：分组、反转、重连

> 地图原文明确「尚未建立正式的逐考点—逐题多对多映射，须在选题阶段按每行独立验收目标核实，不能把同模块全部考点视为已覆盖」。故此处不虚构更多考点 ID；示范／无提示巩固／变式迁移三层次的判定依赖缺失的双向索引清单，本轮标记为未评定。

## 题目描述

给你链表的头节点 `head` ，每 `k`* *个节点一组进行翻转，请你返回修改后的链表。

`k` 是一个正整数，它的值小于或等于链表的长度。如果节点总数不是 `k`* *的整数倍，那么请将最后剩余的节点保持原有顺序。

你不能只是单纯的改变节点内部的值，而是需要实际进行节点交换。





**示例 1：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.com/uploads/2020/10/03/reverse_ex1.jpg)
```
输入：head = [1,2,3,4,5], k = 2
输出：[2,1,4,3,5]
```


**示例 2：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.com/uploads/2020/10/03/reverse_ex2.jpg)
```
输入：head = [1,2,3,4,5], k = 3
输出：[3,2,1,4,5]
```


**提示：**


- 链表中的节点数目为 `n`


- `1 <= k <= n <= 5000`


- `0 <= Node.val <= 1000`



**进阶：**你可以设计一个只用 `O(1)` 额外内存空间的算法解决此问题吗？

## 输入输出 / 接口

官方 `metaData` 接口定义（原样转录）：

```json
{
  "name": "reverseKGroup",
  "params": [
    {
      "name": "head",
      "type": "ListNode"
    },
    {
      "name": "k",
      "type": "integer"
    }
  ],
  "return": {
    "type": "ListNode"
  }
}
```

官方 C++ 代码模板（**仅接口模板，函数体为空，不是题解、不是参考实现**）：

```cpp
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        
    }
};
```

## 示例

题面内已含示例（见上节「题目描述」），本轮按原文完整保留，未另行拆分或改写。

官方 `exampleTestcases`（评测样例输入，结构化字段）：

```
[1,2,3,4,5]
2
[1,2,3,4,5]
3
```

官方 `sampleTestCase`：

```
[1,2,3,4,5]
2
```

## 数据范围 / 约束

- 链表中的节点数目为 `n`


- `1 <= k <= n <= 5000`


- `0 <= Node.val <= 1000`

平台题目标签：递归、链表

<details>
<summary>参考题解区（独立训练完成后再展开；已收录 1 篇力扣官方题解全文）</summary>

### 官方题解核验结果

- 取回通道：leetcode.cn 公开 GraphQL `questionSolutionArticles`（题解列表，按发布主体筛选）→ `solutionArticle(slug)`（单篇全文）；未登录、未绕过付费／反爬，公开页面自身使用的数据接口。
- 发布主体核验：逐篇核对 `author.username == LeetCode-Solution` 且 `author.profile.realName == 力扣官方题解`，即力扣平台官方账号，符合「只有平台官方明确发布才标官方」的要求。
- 结论：**已取得 1 篇可核验的官方题解全文**，原样收录于下文；不改写、不冒充、不掺入第三方或 AI 题解。
- 题解列表入口：<https://leetcode.cn/problems/reverse-nodes-in-k-group/solutions/> —— 为 solutions 聚合页，**不等于官方题解**；其中含平台用户投稿与第三方作者内容，发布主体需逐条核验。
- 英文 Editorial 入口：<https://leetcode.com/problems/reverse-nodes-in-k-group/editorial/> —— 交接材料记录英文 Editorial 页面「仅标题匹配」；本轮未核验正文与发布主体，未绕过登录／Premium，不作为已下载题解。
- 可靠第三方原文入口：本轮未逐条核验第三方题解作者与出处，不列具体条目。
- 本轮题解列表实际状态：`official-fulltext`；列表返回总数 6502；已翻页 1 页（每页 20）。

### 解法 / 参考代码 / 复杂度

- 解法：官方题解全文原样收录（见下节），本轮不编写、不改写、不推断解法说明。
- 参考代码：官方题解全文内含多语言代码块，原样保留；未独立改写，未额外生成 C++17 实现。
- 时间/空间复杂度：官方原文含复杂度／O(...) 表述，随全文原样保留。
- 编译/样例/边界测试：未执行；本地通过与实际在线 AC 均未声称。

### 官方题解全文（力扣官方题解，原样收录）

#### 1. K 个一组翻转链表

- 原文链接：<https://leetcode.cn/problems/reverse-nodes-in-k-group/solutions/R4xJ9y/>
- 作者：力扣官方题解（`LeetCode-Solution`），平台官方账号，已核验
- 原文内容 SHA-256：`5c885ca59b454d3e548bfbb4de1a8e575331f2198061bbf475a3f5a7a02607b3`；字符数 7270
- 内嵌媒体引用：20 处（图片／视频资源以原文引用形式保留，媒体文件本轮未下载）

#### 方法一：模拟

**思路与算法**

本题的目标非常清晰易懂，不涉及复杂的算法，但是实现过程中需要考虑的细节比较多，容易写出冗长的代码。主要考查面试者设计的能力。

我们需要把链表节点按照 `k` 个一组分组，所以可以使用一个指针 `head` 依次指向每组的头节点。这个指针每次向前移动 `k` 步，直至链表结尾。对于每个分组，我们先判断它的长度是否大于等于 `k`。若是，我们就翻转这部分链表，否则不需要翻转。

接下来的问题就是如何翻转一个分组内的子链表。翻转一个链表并不难，过程可以参考「[206. 反转链表](https://leetcode.cn/problems/reverse-linked-list/)」。但是对于一个子链表，除了翻转其本身之外，还需要将子链表的头部与上一个子链表连接，以及子链表的尾部与下一个子链表连接。如下图所示：

![fig1](https://assets.leetcode.cn/solution-static/25/25_fig1.png)

因此，在翻转子链表的时候，我们不仅需要子链表头节点 `head`，还需要有 `head` 的上一个节点 `pre`，以便翻转完后把子链表再接回 `pre`。

但是对于第一个子链表，它的头节点 `head` 前面是没有节点 `pre` 的。太麻烦了！难道只能特判了吗？答案是否定的。没有条件，我们就创造条件；没有节点，我们就创建一个节点。我们新建一个节点，把它接到链表的头部，让它作为 `pre` 的初始值，这样 `head` 前面就有了一个节点，我们就可以避开链表头部的边界条件。这么做还有一个好处，下面我们会看到。

反复移动指针 `head` 与 `pre`，对 `head` 所指向的子链表进行翻转，直到结尾，我们就得到了答案。下面我们该返回函数值了。

有的同学可能发现这又是一件麻烦事：链表翻转之后，链表的头节点发生了变化，那么应该返回哪个节点呢？照理来说，前 `k` 个节点翻转之后，链表的头节点应该是第 `k` 个节点。那么要在遍历过程中记录第 `k` 个节点吗？但是如果链表里面没有 `k` 个节点，答案又还是原来的头节点。我们又多了一大堆循环和判断要写，太崩溃了！

等等！还记得我们创建了节点 `pre` 吗？这个节点一开始被连接到了头节点的前面，而无论之后链表有没有翻转，它的 `next` 指针都会指向正确的头节点。那么我们只要返回它的下一个节点就好了。至此，问题解决。

<![fig1](https://assets.leetcode.cn/solution-static/25/1.PNG),![fig2](https://assets.leetcode.cn/solution-static/25/2.PNG),![fig3](https://assets.leetcode.cn/solution-static/25/3.PNG),![fig4](https://assets.leetcode.cn/solution-static/25/4.PNG),![fig5](https://assets.leetcode.cn/solution-static/25/5.PNG),![fig6](https://assets.leetcode.cn/solution-static/25/6.PNG),![fig7](https://assets.leetcode.cn/solution-static/25/7.PNG),![fig8](https://assets.leetcode.cn/solution-static/25/8.PNG),![fig9](https://assets.leetcode.cn/solution-static/25/9.PNG),![fig10](https://assets.leetcode.cn/solution-static/25/10.PNG),![fig11](https://assets.leetcode.cn/solution-static/25/11.PNG),![fig12](https://assets.leetcode.cn/solution-static/25/12.PNG),![fig13](https://assets.leetcode.cn/solution-static/25/13.PNG),![fig14](https://assets.leetcode.cn/solution-static/25/14.PNG),![fig15](https://assets.leetcode.cn/solution-static/25/15.PNG),![fig16](https://assets.leetcode.cn/solution-static/25/16.PNG),![fig17](https://assets.leetcode.cn/solution-static/25/17.PNG),![fig18](https://assets.leetcode.cn/solution-static/25/18.PNG),![fig19](https://assets.leetcode.cn/solution-static/25/19.PNG)>

```Python [sol1-Python3]
class Solution:
    # 翻转一个子链表，并且返回新的头与尾
    def reverse(self, head: ListNode, tail: ListNode):
        prev = tail.next
        p = head
        while prev != tail:
            nex = p.next
            p.next = prev
            prev = p
            p = nex
        return tail, head

    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        hair = ListNode(0)
        hair.next = head
        pre = hair

        while head:
            tail = pre
            # 查看剩余部分长度是否大于等于 k
            for i in range(k):
                tail = tail.next
                if not tail:
                    return hair.next
            nex = tail.next
            head, tail = self.reverse(head, tail)
            # 把子链表重新接回原链表
            pre.next = head
            tail.next = nex
            pre = tail
            head = tail.next
        
        return hair.next
```

```C++ [sol1-C++]
class Solution {
public:
    // 翻转一个子链表，并且返回新的头与尾
    pair<ListNode*, ListNode*> myReverse(ListNode* head, ListNode* tail) {
        ListNode* prev = tail->next;
        ListNode* p = head;
        while (prev != tail) {
            ListNode* nex = p->next;
            p->next = prev;
            prev = p;
            p = nex;
        }
        return {tail, head};
    }

    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode* hair = new ListNode(0);
        hair->next = head;
        ListNode* pre = hair;

        while (head) {
            ListNode* tail = pre;
            // 查看剩余部分长度是否大于等于 k
            for (int i = 0; i < k; ++i) {
                tail = tail->next;
                if (!tail) {
                    return hair->next;
                }
            }
            ListNode* nex = tail->next;
            // 这里是 C++17 的写法，也可以写成
            // pair<ListNode*, ListNode*> result = myReverse(head, tail);
            // head = result.first;
            // tail = result.second;
            tie(head, tail) = myReverse(head, tail);
            // 把子链表重新接回原链表
            pre->next = head;
            tail->next = nex;
            pre = tail;
            head = tail->next;
        }

        return hair->next;
    }
};
```

```Java [sol1-Java]
class Solution {
    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode hair = new ListNode(0);
        hair.next = head;
        ListNode pre = hair;

        while (head != null) {
            ListNode tail = pre;
            // 查看剩余部分长度是否大于等于 k
            for (int i = 0; i < k; ++i) {
                tail = tail.next;
                if (tail == null) {
                    return hair.next;
                }
            }
            ListNode nex = tail.next;
            ListNode[] reverse = myReverse(head, tail);
            head = reverse[0];
            tail = reverse[1];
            // 把子链表重新接回原链表
            pre.next = head;
            tail.next = nex;
            pre = tail;
            head = tail.next;
        }

        return hair.next;
    }

    public ListNode[] myReverse(ListNode head, ListNode tail) {
        ListNode prev = tail.next;
        ListNode p = head;
        while (prev != tail) {
            ListNode nex = p.next;
            p.next = prev;
            prev = p;
            p = nex;
        }
        return new ListNode[]{tail, head};
    }
}
```

```JavaScript [sol1-JavaScript]
const myReverse = (head, tail) => {
    let prev = tail.next;
    let p = head;
    while (prev !== tail) {
        const nex = p.next;
        p.next = prev;
        prev = p;
        p = nex;
    }
    return [tail, head];
}
var reverseKGroup = function(head, k) {
    const hair = new ListNode(0);
    hair.next = head;
    let pre = hair;

    while (head) {
        let tail = pre;
        // 查看剩余部分长度是否大于等于 k
        for (let i = 0; i < k; ++i) {
            tail = tail.next;
            if (!tail) {
                return hair.next;
            }
        }
        const nex = tail.next;
        [head, tail] = myReverse(head, tail);
        // 把子链表重新接回原链表
        pre.next = head;
        tail.next = nex;
        pre = tail;
        head = tail.next;
    }
    return hair.next;
};
```

```golang [sol1-Golang]
func reverseKGroup(head *ListNode, k int) *ListNode {
    hair := &ListNode{Next: head}
    pre := hair

    for head != nil {
        tail := pre
        for i := 0; i < k; i++ {
            tail = tail.Next
            if tail == nil {
                return hair.Next
            }
        }
        nex := tail.Next
        head, tail = myReverse(head, tail)
        pre.Next = head
        tail.Next = nex
        pre = tail
        head = tail.Next
    }
    return hair.Next
}

func myReverse(head, tail *ListNode) (*ListNode, *ListNode) {
    prev := tail.Next
    p := head
    for prev != tail {
        nex := p.Next
        p.Next = prev
        prev = p
        p = nex
    }
    return tail, head
}
```

**复杂度分析**

- 时间复杂度：$O(n)$，其中 $n$ 为链表的长度。`head` 指针会在 $O(\lfloor \frac{n}{k} \rfloor)$ 个节点上停留，每次停留需要进行一次 $O(k)$ 的翻转操作。

- 空间复杂度：$O(1)$，我们只需要建立常数个变量。

### 验收状态

- 题面：已取得并核验题号／题名／条件／示例／约束／接口
- 官方题解：已取得全文 1 篇（official-fulltext）
- 下载状态：题面 成功；官方题解 成功
- 覆盖层次（典型示范／无提示巩固／变式迁移）：未评定，待 GPT 用双向索引清单核定。

</details>
