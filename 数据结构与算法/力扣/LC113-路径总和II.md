# LC113 路径总和 II

> 课程原题登记题。题面与参考解分区，题解放在折叠区内，独立训练时不要展开。

## 题号与原题名

- 题号：LC113（LeetCode frontend id `113`）
- 原题名：路径总和 II（英文原题名：Path Sum II）
- 难度：Medium

## 来源与定位

- 原始 URL：<https://leetcode.cn/problems/path-sum-ii/>
- 课程定位：C31–36；T p178（六份知识地图「05-树与二叉树」原题保留清单）
- 知识地图文件：`数据结构与算法/05-树与二叉树/05-树与二叉树-知识地图.md`
- 取得通道：未登录公开页面 HTTP GET；从 SSR 内嵌 __NEXT_DATA__.questionDetail 提取官方题面字段
- 发布主体：力扣 LeetCode（leetcode.cn）题库页面；题面为平台官方题目内容。
- 是否付费限定：否
- 请求记录：3 次尝试；000(0B)；000(0B)；200(244314B)

## 考点与训练用途

完整考点 ID（地图考点表中明确引用本题号的行）：

- `dsa--ch05--m10--k104`（required）；独立验收目标：根到叶路径、剩余和、递归回溯、路径复制；考虑输出总长度与负数；地图来源定位：C31–36; T5.10

登记行关联模块：`dsa--ch05--m04`、`dsa--ch05--m05`、`dsa--ch05--m10`

训练用途（地图登记说明）：根到叶回溯

> 地图原文明确「尚未建立正式的逐考点—逐题多对多映射，须在选题阶段按每行独立验收目标核实，不能把同模块全部考点视为已覆盖」。故此处不虚构更多考点 ID；示范／无提示巩固／变式迁移三层次的判定依赖缺失的双向索引清单，本轮标记为未评定。

## 题目描述

给你二叉树的根节点 `root` 和一个整数目标和 `targetSum` ，找出所有 **从根节点到叶子节点** 路径总和等于给定目标和的路径。**叶子节点** 是指没有子节点的节点。

**示例 1：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.com/uploads/2021/01/18/pathsumii1.jpg)
```
输入：root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
输出：[[5,4,11,2],[5,8,4,5]]
```


**示例 2：**

> [题面原图引用（未下载、未猜图）](https://assets.leetcode.com/uploads/2021/01/18/pathsum2.jpg)
```
输入：root = [1,2,3], targetSum = 5
输出：[]
```


**示例 3：**
```
输入：root = [1,2], targetSum = 0
输出：[]
```


**提示：**


- 树中节点总数在范围 `[0, 5000]` 内


- `-1000 <= Node.val <= 1000`


- `-1000 <= targetSum <= 1000`

## 输入输出 / 接口

官方 `metaData` 接口定义（原样转录）：

```json
{
  "name": "pathSum",
  "params": [
    {
      "name": "root",
      "type": "TreeNode"
    },
    {
      "name": "targetSum",
      "type": "integer"
    }
  ],
  "return": {
    "type": "list<list<integer>>",
    "dealloc": true
  }
}
```

官方 C++ 代码模板（**仅接口模板，函数体为空，不是题解、不是参考实现**）：

```cpp
/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        
    }
};
```

## 示例

题面内已含示例（见上节「题目描述」），本轮按原文完整保留，未另行拆分或改写。

官方 `exampleTestcases`（评测样例输入，结构化字段）：

```
[5,4,8,11,null,13,4,7,2,null,null,5,1]
22
[1,2,3]
5
[1,2]
0
```

官方 `sampleTestCase`：

```
[5,4,8,11,null,13,4,7,2,null,null,5,1]
22
```

## 数据范围 / 约束

- 树中节点总数在范围 `[0, 5000]` 内


- `-1000 <= Node.val <= 1000`


- `-1000 <= targetSum <= 1000`

平台题目标签：树、深度优先搜索、回溯、二叉树

<details>
<summary>参考题解区（独立训练完成后再展开；已收录 1 篇力扣官方题解全文）</summary>

### 官方题解核验结果

- 取回通道：leetcode.cn 公开 GraphQL `questionSolutionArticles`（题解列表，按发布主体筛选）→ `solutionArticle(slug)`（单篇全文）；未登录、未绕过付费／反爬，公开页面自身使用的数据接口。
- 发布主体核验：逐篇核对 `author.username == LeetCode-Solution` 且 `author.profile.realName == 力扣官方题解`，即力扣平台官方账号，符合「只有平台官方明确发布才标官方」的要求。
- 结论：**已取得 1 篇可核验的官方题解全文**，原样收录于下文；不改写、不冒充、不掺入第三方或 AI 题解。
- 题解列表入口：<https://leetcode.cn/problems/path-sum-ii/solutions/> —— 为 solutions 聚合页，**不等于官方题解**；其中含平台用户投稿与第三方作者内容，发布主体需逐条核验。
- 英文 Editorial 入口：<https://leetcode.com/problems/path-sum-ii/editorial/> —— 交接材料记录英文 Editorial 页面「仅标题匹配」；本轮未核验正文与发布主体，未绕过登录／Premium，不作为已下载题解。
- 可靠第三方原文入口：本轮未逐条核验第三方题解作者与出处，不列具体条目。
- 本轮题解列表实际状态：`official-fulltext`；列表返回总数 2775；已翻页 1 页（每页 20）。

### 解法 / 参考代码 / 复杂度

- 解法：官方题解全文原样收录（见下节），本轮不编写、不改写、不推断解法说明。
- 参考代码：官方题解全文内含多语言代码块，原样保留；未独立改写，未额外生成 C++17 实现。
- 时间/空间复杂度：官方原文含复杂度／O(...) 表述，随全文原样保留。
- 编译/样例/边界测试：未执行；本地通过与实际在线 AC 均未声称。

### 官方题解全文（力扣官方题解，原样收录）

#### 1. 路径总和 II

- 原文链接：<https://leetcode.cn/problems/path-sum-ii/solutions/l2fzRn/>
- 作者：力扣官方题解（`LeetCode-Solution`），平台官方账号，已核验
- 原文内容 SHA-256：`cd48c096204315ba514be04b0646f93443c5ef26196013798813394510204074`；字符数 11859
- 内嵌媒体引用：0 处（图片／视频资源以原文引用形式保留，媒体文件本轮未下载）

#### 前言

注意到本题的要求是，找到**所有**满足从「根节点」到某个「叶子节点」经过的路径上的节点之和等于目标和的路径。核心思想是对树进行一次遍历，在遍历时记录从根节点到当前节点的路径和，以防止重复计算。

#### 方法一：深度优先搜索

**思路及算法**

我们可以采用深度优先搜索的方式，枚举每一条从根节点到叶子节点的路径。当我们遍历到叶子节点，且此时路径和恰为目标和时，我们就找到了一条满足条件的路径。

**代码**

```C++ [sol1-C++]
class Solution {
public:
    vector<vector<int>> ret;
    vector<int> path;

    void dfs(TreeNode* root, int targetSum) {
        if (root == nullptr) {
            return;
        }
        path.emplace_back(root->val);
        targetSum -= root->val;
        if (root->left == nullptr && root->right == nullptr && targetSum == 0) {
            ret.emplace_back(path);
        }
        dfs(root->left, targetSum);
        dfs(root->right, targetSum);
        path.pop_back();
    }

    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        dfs(root, targetSum);
        return ret;
    }
};
```

```Java [sol1-Java]
class Solution {
    List<List<Integer>> ret = new LinkedList<List<Integer>>();
    Deque<Integer> path = new LinkedList<Integer>();

    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        dfs(root, targetSum);
        return ret;
    }

    public void dfs(TreeNode root, int targetSum) {
        if (root == null) {
            return;
        }
        path.offerLast(root.val);
        targetSum -= root.val;
        if (root.left == null && root.right == null && targetSum == 0) {
            ret.add(new LinkedList<Integer>(path));
        }
        dfs(root.left, targetSum);
        dfs(root.right, targetSum);
        path.pollLast();
    }
}
```

```Python [sol1-Python3]
class Solution:
    def pathSum(self, root: TreeNode, targetSum: int) -> List[List[int]]:
        ret = list()
        path = list()
        
        def dfs(root: TreeNode, targetSum: int):
            if not root:
                return
            path.append(root.val)
            targetSum -= root.val
            if not root.left and not root.right and targetSum == 0:
                ret.append(path[:])
            dfs(root.left, targetSum)
            dfs(root.right, targetSum)
            path.pop()
        
        dfs(root, targetSum)
        return ret
```

```Golang [sol1-Golang]
func pathSum(root *TreeNode, targetSum int) (ans [][]int) {
    path := []int{}
    var dfs func(*TreeNode, int)
    dfs = func(node *TreeNode, left int) {
        if node == nil {
            return
        }
        left -= node.Val
        path = append(path, node.Val)
        defer func() { path = path[:len(path)-1] }()
        if node.Left == nil && node.Right == nil && left == 0 {
            ans = append(ans, append([]int(nil), path...))
            return
        }
        dfs(node.Left, left)
        dfs(node.Right, left)
    }
    dfs(root, targetSum)
    return
}
```

```C [sol1-C]
int** ret;
int retSize;
int* retColSize;

int* path;
int pathSize;

void dfs(struct TreeNode* root, int targetSum) {
    if (root == NULL) {
        return;
    }
    path[pathSize++] = root->val;
    targetSum -= root->val;
    if (root->left == NULL && root->right == NULL && targetSum == 0) {
        int* tmp = malloc(sizeof(int) * pathSize);
        memcpy(tmp, path, sizeof(int) * pathSize);
        ret[retSize] = tmp;
        retColSize[retSize++] = pathSize;
    }
    dfs(root->left, targetSum);
    dfs(root->right, targetSum);
    pathSize--;
}

int** pathSum(struct TreeNode* root, int targetSum, int* returnSize, int** returnColumnSizes) {
    ret = malloc(sizeof(int*) * 2001);
    retColSize = malloc(sizeof(int) * 2001);
    path = malloc(sizeof(int) * 2001);
    retSize = pathSize = 0;
    dfs(root, targetSum);
    *returnColumnSizes = retColSize;
    *returnSize = retSize;
    return ret;
}
```

**复杂度分析**

- 时间复杂度：$O(N^2)$，其中 $N$ 是树的节点数。在最坏情况下，树的上半部分为链状，下半部分为完全二叉树，并且从根节点到每一个叶子节点的路径都符合题目要求。此时，路径的数目为 $O(N)$，并且每一条路径的节点个数也为 $O(N)$，因此要将这些路径全部添加进答案中，时间复杂度为 $O(N^2)$。 
  
- 空间复杂度：$O(N)$，其中 $N$ 是树的节点数。空间复杂度主要取决于栈空间的开销，栈中的元素个数不会超过树的节点数。

#### 方法二：广度优先搜索

**思路及算法**

我们也可以采用广度优先搜索的方式，遍历这棵树。当我们遍历到叶子节点，且此时路径和恰为目标和时，我们就找到了一条满足条件的路径。

为了节省空间，我们使用哈希表记录树中的每一个节点的父节点。每次找到一个满足条件的节点，我们就从该节点出发不断向父节点迭代，即可还原出从根节点到当前节点的路径。

**代码**

```C++ [sol2-C++]
class Solution {
public:
    vector<vector<int>> ret;
    unordered_map<TreeNode*, TreeNode*> parent;

    void getPath(TreeNode* node) {
        vector<int> tmp;
        while (node != nullptr) {
            tmp.emplace_back(node->val);
            node = parent[node];
        }
        reverse(tmp.begin(), tmp.end());
        ret.emplace_back(tmp);
    }

    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) {
            return ret;
        }

        queue<TreeNode*> que_node;
        queue<int> que_sum;
        que_node.emplace(root);
        que_sum.emplace(0);

        while (!que_node.empty()) {
            TreeNode* node = que_node.front();
            que_node.pop();
            int rec = que_sum.front() + node->val;
            que_sum.pop();

            if (node->left == nullptr && node->right == nullptr) {
                if (rec == targetSum) {
                    getPath(node);
                }
            } else {
                if (node->left != nullptr) {
                    parent[node->left] = node;
                    que_node.emplace(node->left);
                    que_sum.emplace(rec);
                }
                if (node->right != nullptr) {
                    parent[node->right] = node;
                    que_node.emplace(node->right);
                    que_sum.emplace(rec);
                }
            }
        }

        return ret;
    }
};
```

```Java [sol2-Java]
class Solution {
    List<List<Integer>> ret = new LinkedList<List<Integer>>();
    Map<TreeNode, TreeNode> map = new HashMap<TreeNode, TreeNode>();

    public List<List<Integer>> pathSum(TreeNode root, int targetSum) {
        if (root == null) {
            return ret;
        }

        Queue<TreeNode> queueNode = new LinkedList<TreeNode>();
        Queue<Integer> queueSum = new LinkedList<Integer>();
        queueNode.offer(root);
        queueSum.offer(0);

        while (!queueNode.isEmpty()) {
            TreeNode node = queueNode.poll();
            int rec = queueSum.poll() + node.val;

            if (node.left == null && node.right == null) {
                if (rec == targetSum) {
                    getPath(node);
                }
            } else {
                if (node.left != null) {
                    map.put(node.left, node);
                    queueNode.offer(node.left);
                    queueSum.offer(rec);
                }
                if (node.right != null) {
                    map.put(node.right, node);
                    queueNode.offer(node.right);
                    queueSum.offer(rec);
                }
            }
        }

        return ret;
    }

    public void getPath(TreeNode node) {
        List<Integer> temp = new LinkedList<Integer>();
        while (node != null) {
            temp.add(node.val);
            node = map.get(node);
        }
        Collections.reverse(temp);
        ret.add(new LinkedList<Integer>(temp));
    }
}
```

```Python [sol2-Python3]
class Solution:
    def pathSum(self, root: TreeNode, targetSum: int) -> List[List[int]]:
        ret = list()
        parent = collections.defaultdict(lambda: None)

        def getPath(node: TreeNode):
            tmp = list()
            while node:
                tmp.append(node.val)
                node = parent[node]
            ret.append(tmp[::-1])

        if not root:
            return ret
        
        que_node = collections.deque([root])
        que_total = collections.deque([0])

        while que_node:
            node = que_node.popleft()
            rec = que_total.popleft() + node.val

            if not node.left and not node.right:
                if rec == targetSum:
                    getPath(node)
            else:
                if node.left:
                    parent[node.left] = node
                    que_node.append(node.left)
                    que_total.append(rec)
                if node.right:
                    parent[node.right] = node
                    que_node.append(node.right)
                    que_total.append(rec)

        return ret
```

```Golang [sol2-Golang]
type pair struct {
    node *TreeNode
    left int
}

func pathSum(root *TreeNode, targetSum int) (ans [][]int) {
    if root == nil {
        return
    }

    parent := map[*TreeNode]*TreeNode{}

    getPath := func(node *TreeNode) (path []int) {
        for ; node != nil; node = parent[node] {
            path = append(path, node.Val)
        }
        for i, j := 0, len(path)-1; i < j; i++ {
            path[i], path[j] = path[j], path[i]
            j--
        }
        return
    }

    queue := []pair{{root, targetSum}}
    for len(queue) > 0 {
        p := queue[0]
        queue = queue[1:]
        node := p.node
        left := p.left - node.Val
        if node.Left == nil && node.Right == nil {
            if left == 0 {
                ans = append(ans, getPath(node))
            }
        } else {
            if node.Left != nil {
                parent[node.Left] = node
                queue = append(queue, pair{node.Left, left})
            }
            if node.Right != nil {
                parent[node.Right] = node
                queue = append(queue, pair{node.Right, left})
            }
        }
    }

    return
}
```

```C [sol2-C]
int** ret;
int retSize;
int* retColSize;

int* path;
int pathSize;

typedef struct {
    struct TreeNode* key;
    struct TreeNode* val;
    UT_hash_handle hh;
} hashTable;

hashTable* parent;

void insertHashTable(struct TreeNode* x, struct TreeNode* y) {
    hashTable* rec = malloc(sizeof(hashTable));
    rec->key = x;
    rec->val = y;
    HASH_ADD_PTR(parent, key, rec);
}

struct TreeNode* queryHashTable(struct TreeNode* x) {
    hashTable* rec;
    HASH_FIND_PTR(parent, &x, rec);
    return rec->val;
}

void getPath(struct TreeNode* node) {
    int* tmp = malloc(sizeof(int) * 2001);
    int tmpSize = 0;
    while (node != NULL) {
        tmp[tmpSize++] = node->val;
        node = queryHashTable(node);
    }
    for (int i = 0; i < tmpSize / 2; i++) {
        int t = tmp[i];
        tmp[i] = tmp[tmpSize - 1 - i], tmp[tmpSize - 1 - i] = t;
    }
    ret[retSize] = tmp;
    retColSize[retSize++] = tmpSize;
}

int** pathSum(struct TreeNode* root, int targetSum, int* returnSize, int** returnColumnSizes) {
    ret = malloc(sizeof(int*) * 2001);
    retColSize = malloc(sizeof(int) * 2001);
    path = malloc(sizeof(int) * 2001);
    retSize = pathSize = 0;
    parent = NULL;
    insertHashTable(root, NULL);

    if (root == NULL) {
        *returnColumnSizes = retColSize;
        *returnSize = retSize;
        return ret;
    }

    struct TreeNode* que_node[10001];
    int que_sum[10001];
    int left = 0, right = 0;
    que_node[right] = root;
    que_sum[right++] = 0;

    while (left < right) {
        struct TreeNode* node = que_node[left];
        int rec = que_sum[left++] + node->val;
        if (node->left == NULL && node->right == NULL) {
            if (rec == targetSum) {
                getPath(node);
            }
        } else {
            if (node->left != NULL) {
                insertHashTable(node->left, node);
                que_node[right] = node->left;
                que_sum[right++] = rec;
            }
            if (node->right != NULL) {
                insertHashTable(node->right, node);
                que_node[right] = node->right;
                que_sum[right++] = rec;
            }
        }
    }

    *returnColumnSizes = retColSize;
    *returnSize = retSize;
    return ret;
}
```

**复杂度分析**

- 时间复杂度：$O(N^2)$，其中 $N$ 是树的节点数。分析思路与方法一相同。
  
- 空间复杂度：$O(N)$，其中 $N$ 是树的节点数。空间复杂度主要取决于哈希表和队列空间的开销，哈希表需要存储除根节点外的每个节点的父节点，队列中的元素个数不会超过树的节点数。

### 验收状态

- 题面：已取得并核验题号／题名／条件／示例／约束／接口
- 官方题解：已取得全文 1 篇（official-fulltext）
- 下载状态：题面 成功；官方题解 成功
- 覆盖层次（典型示范／无提示巩固／变式迁移）：未评定，待 GPT 用双向索引清单核定。

</details>
