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

// 
class Solution {
public:
    ListNode* partition(ListNode* head, int x) {
        ListNode* dummy = new ListNode(0,head);
        ListNode* l = dummy;
        ListNode* r = nullptr;

        while(l->next && l->next->val < x) {
            l = l->next;
        }

        if(!l->next) {
            delete dummy;
            return head;
        }
        r = l->next;

        while(r->next) {
            if(r->next->val < x) {
                ListNode* t = r->next;
                r->next = r->next->next;
                t->next = l->next;
                l = l->next = t;    // 忘记移动左前驱了
            }
            else {
                r = r->next;
            }
        }
        head = dummy->next;
        delete dummy;
        return head;
    }
};
// 头结点不是首元结点，题意有误吧。注意到课本和网站上的题目描述有差异