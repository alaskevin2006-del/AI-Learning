/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
// class Solution {
// public:
//     bool hasCycle(ListNode *head) {
//         if(head == nullptr || head->next == nullptr) {
//             return false;
//         }

//         ListNode* fast = head;
//         ListNode* slow = head;

//         while(true) {
//             fast = fast->next;
//             if(fast == nullptr) {
//                 return false;
//             }

//             fast = fast->next;
//             if(fast == nullptr) {
//                 return false;
//             }

//             slow = slow->next;
//             if(fast == slow) {
//                 return true;
//             }
//         }
//     }
// };

//======以上为历史解答=======
class Solution {
public:
    bool hasCycle(ListNode *head) {
        if(!head || !head->next) {
            return false;
        }

        ListNode* f = head->next;
        ListNode* s = head;
        while(f && f->next && f != s) {
            f = f->next->next;
            s = s->next;
        }
        if(f == s) {
            return true;
        }
        return false;
    }
};