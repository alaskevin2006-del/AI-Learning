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
    ListNode* rotateRight(ListNode* head, int k) {
        ListNode* dummy = new ListNode(0,head);
        ListNode* f = dummy;

        int len = 0;
        while(f->next) {
            len++;
            f = f->next;
        }

        f = dummy;
        k %= len;
        for(int i = 0 ; i < k ; i++) {
            f = f->next;
        }

        ListNode* s = dummy;
        while(f->next != nullptr) {
            f = f->next;
            s = s->next;
        }
        f->next= dummy->next;
        dummy->next = s->next;
        s->next = nullptr;
        head = dummy->next;
        delete dummy;
        return head;
    }
};
// 移动边界存在混乱，主要是要不要减一的问题，相差k和移动几步先得问题
// 一开始就想到了k会大于表长，但还是没做校验想着一步一步来，编译报错却没意识到是这个的问题