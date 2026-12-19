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
//     ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
//         if(list1 == nullptr) {
//             return list2;
//         }
//         if(list2 == nullptr) {
//             return list1;
//         }

//         ListNode* head = nullptr;
//         ListNode* ptr = nullptr;

//         if(list1->val <= list2->val) {
//             head = ptr = list1;
//             list1 = list1->next;
//         }
//         else {
//             head = ptr = list2;
//             list2 = list2->next;
//         }
        
//         while(list1 != nullptr && list2 != nullptr) {
//             if(list1->val <= list2->val) {
//                 ptr->next = list1;
//                 ptr = ptr->next;
//                 list1 = list1->next;
//             }
//             else {
//                 ptr->next = list2;
//                 ptr = ptr->next;
//                 list2 = list2->next;
//             }
//         }

//         if(list1 == nullptr) {
//             ptr->next = list2;
//         }
//         else {
//             ptr->next = list1;
//         }

//         return head;
//     }
// };

// 递归
// class Solution {
// public:
//     ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
//         if(list1 == nullptr) {
//             return list2;
//         }
//         if(list2 == nullptr) {
//             return list1;
//         }

//         if(list1->val <= list2->val) {
//             list1->next = mergeTwoLists(list1->next, list2);
//             return list1;
//         }
//         else {
//             list2->next = mergeTwoLists(list1, list2->next);
//             return list2;
//         }
//         return nullptr;
//     }
// };

//==========以上为历史解答===========
class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        if(list1 == nullptr) {
            return list2;
        }
        if(list2 == nullptr) {
            return list1;
        }

        ListNode* head = new ListNode();
        ListNode* pre = head;
        while(list1 && list2) {
            if(list1->val <= list2->val) {
                pre = pre->next = list1;
                list1 = list1->next;
                pre->next = nullptr;
            }
            else {
                pre = pre->next = list2;
                list2 = list2->next;
                pre->next = nullptr;
            }
        }
        if(list1) {
            pre->next = list1;
        }
        else {
            pre->next = list2;
        }
        return head->next;
    }
};