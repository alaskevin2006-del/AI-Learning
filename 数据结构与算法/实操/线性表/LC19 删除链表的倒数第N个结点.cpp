// /**
//  * Definition for singly-linked list.
//  * struct ListNode {
//  *     int val;
//  *     ListNode *next;
//  *     ListNode() : val(0), next(nullptr) {}
//  *     ListNode(int x) : val(x), next(nullptr) {}
//  *     ListNode(int x, ListNode *next) : val(x), next(next) {}
//  * };
//  */
// class Solution {
// public:
//     ListNode* removeNthFromEnd(ListNode* head, int n) {
//         ListNode* pre = new ListNode(0, head);
//         vector<ListNode*> list;
//         list.push_back(pre);
        
//         ListNode* ptr = head;
//         while(ptr) {
//             list.push_back(ptr);
//             ptr = ptr->next;
//         }

//         int len = list.size();
//         if(len < n + 1) {
//             return nullptr;
//         }

//         ptr = list[len - n - 1];
//         ListNode* next = ptr->next;
//         ptr->next = ptr->next->next;
//         delete next;

//         return pre->next;
//     }
// };

//============以上为历史解答==========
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
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* f = dummy;

        int cnt = 0;
        while(cnt < n && f) {
            cnt++;
            f = f->next;
        }

        if(cnt < n) {
            delete dummy;
            return head;
        }

        ListNode* s = dummy;
        while(f->next) {
            f = f->next;
            s = s->next;
        }
        
        f = s->next;
        s->next = s->next->next;
        delete f;
        head = dummy->next;
        delete dummy;
        return head;
    }
};