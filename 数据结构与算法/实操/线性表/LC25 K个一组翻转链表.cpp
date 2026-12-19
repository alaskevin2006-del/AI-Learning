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
// class Solution {
// public:
//     ListNode* reverseKGroup(ListNode* head, int k) {
//         ListNode* dummy = new ListNode(0, nullptr);
//         ListNode* pre = dummy;

//         ListNode* ptr = head;
//         while(head != nullptr) {
//             int cnt = 0;
//             ListNode* suc = ptr;
//             while(cnt < k && ptr != nullptr) {
//                 ListNode* t = ptr;
//                 ptr = ptr->next;
//                 t->next = pre->next;
//                 pre->next = t;
//                 cnt++;
//             }
//             if(cnt < k) {
//                 ptr = pre->next;
//                 while(ptr != nullptr) {
//                     ListNode* t = ptr;
//                     ptr = ptr->next;
//                     t->next = pre->next;
//                     pre->next = t;
//                 }
//                 break;
//             }
//             pre = suc;
//         }
//         head = dummy->next;
//         delete dummy;
//         return head;
//     }
// };

// 上面错的好

class Solution {
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode* dummy = new ListNode(0, nullptr);
        ListNode* pre = dummy;

        ListNode* ptr = head;
        while(head != nullptr) {
            int cnt = 0;
            ListNode* suc = ptr;
            while(cnt < k && ptr != nullptr) {
                ListNode* t = ptr;
                ptr = ptr->next;
                t->next = pre->next;
                pre->next = t;
                cnt++;
            }

            // 最后不满k的组有问题
            if(cnt < k) {
                ptr = pre->next;
                pre->next = nullptr;    // 未置空会死循环
                while(ptr != nullptr) {
                    ListNode* t = ptr;
                    ptr = ptr->next;
                    t->next = pre->next;
                    pre->next = t;
                }
                break;
            }
            pre = suc;
        }
        head = dummy->next;
        delete dummy;
        return head;
    }
};