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
    ListNode* removeElements(ListNode* head, int val) {
        if(!head) {
            return head;
        }
        ListNode* dummy =new ListNode(0, head);
        ListNode* pre = dummy;
        while(pre->next) {
            if(pre->next->val == val) {
                ListNode* del = pre->next;
                pre->next = pre->next->next;
                delete del;
            }
            else {
                pre = pre->next;
            }
        }

        head = dummy->next;
        delete dummy;
        return head;
    }
};