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

// 迭代
// class Solution {
// public:
//     ListNode* reverseList(ListNode* head) {
//         ListNode* pre = nullptr;
//         ListNode* cur = head;

//         while(cur != nullptr) {
//             ListNode* next = cur->next;
//             cur->next = pre;
//             pre = cur;
//             cur = next;
//         }

//         return pre;
//     }
// };

// 递归
// class Solution {
// public:
//     ListNode* reverseList(ListNode* head) {
//         if(head == nullptr) {
//             return nullptr;
//         }

//         if(head->next == nullptr) {
//             return head;
//         }

//         ListNode* newHead = reverseList(head->next);
//         head->next->next = head;
//         head->next = nullptr;
//         return newHead;
//     }
// };

//=========以上为历史解答==========
class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        if(head == nullptr) {
            return nullptr;
        }

        ListNode* dummy = new ListNode();
        while(head) {
            ListNode* t =head;
            head = head->next;
            t->next = dummy->next;
            dummy->next = t;
        }
        head = dummy->next;
        delete dummy;
        return head;
    }
};