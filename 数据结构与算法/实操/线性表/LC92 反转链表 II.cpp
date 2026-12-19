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
//     ListNode* reverseBetween(ListNode* head, int left, int right) {
//         ListNode* dummy = new ListNode(0, head);
//         ListNode* pre = dummy;
//         int cnt = 0;
//         while(cnt < left && pre) {
//             cnt++;
//             pre = pre->next;
//         }
//         if(cnt < left) {
//             delete dummy;
//             return head;
//         }

//         ListNode* ptr = pre->next;
//         ListNode* pr = new ListNode(0, nullptr);
//         pre->next = nullptr;    // 要不是昨天这种地方掉过坑，我可能都反应不过来
//         while(cnt <= right && ptr) {
//             cnt++;
//             ListNode* t = ptr;
//             ptr = ptr->next;
//             t->next = pre->next;
//             pre->next = t;
//             pr->next = t;
//         }

//         pr->next = ptr;
//         head = dummy->next;
//         delete dummy;
//         return head;
//     }
// };

// 边界问题
class Solution {
public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* pre = dummy;
        int cnt = 0;
        while(cnt < left - 1 && pre) {
            cnt++;
            pre = pre->next;
        }
        if(cnt < left - 1) {
            delete dummy;
            return head;
        }

        ListNode* ptr = pre->next;
        ListNode* pr = new ListNode(0, ptr);
        pre->next = nullptr;
        while(cnt < right && ptr) {
            cnt++;
            ListNode* t = ptr;
            ptr = ptr->next;
            t->next = pre->next;
            pre->next = t;
        }

        pr->next->next = ptr;
        head = dummy->next;
        delete dummy;
        return head;
    }
};