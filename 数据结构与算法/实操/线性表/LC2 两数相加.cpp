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

// 试错
// class Solution {
// public:
//     ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
//         ListNode* head = new ListNode();
//         head->next = new ListNode(0);
//         ListNode* ptr = head->next;
//         while(l1 != nullptr && l2 != nullptr) {
//             int a = l1->val;
//             int b = l2->val;
//             ptr->val = (a + b) % 10;
//             ptr->next = new ListNode((a + b) / 10);
//             ptr = ptr->next;
//             l1 = l1->next;
//             l2 = l2->next;
//         }
//         if(l1 == nullptr) {
//             ptr = l2;
//         }
//         else {
//             ptr = l1;
//         }

//         return head->next;
//     }
// };

// 
// class Solution {
// public:
//     ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
//         ListNode* head = new ListNode(0);
//         ListNode* l = head;

//         while(l1 != nullptr && l2 != nullptr) {
//             int a = l1->val;
//             int b = l2->val;
//             l->next = new ListNode(a + b + l->val / 10);
//             l->val %= 10;
//             l = l->next;
//             l1 = l1->next;
//             l2 = l2->next;
//         }

//         if(!l1) {
//             while(l2) {
//                 int b = l2->val;
//                 l->next = new ListNode(b + l->val / 10);
//                 l->val %= 10;
//                 l = l->next; 
//                 l2 = l2->next;
//             }
//         }
//         else {
//             while(l1) {
//                 int a = l1->val;
//                 l->next = new ListNode(a + l->val / 10);
//                 l->val %= 10;
//                 l = l->next;
//                 l1 = l1->next; 
//             }
//         }

//         if(l->val > 9) {
//             l->next = new ListNode(l->val / 10);
//             l->val %= 10;
//         }

//         return head->next;
//     }
// };

// class Solution {
// public:
//     ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
//         ListNode* head = nullptr;
//         ListNode* tail = nullptr;
//         int carry = 0;

//         while(l1 || l2 || carry) {
//             int n1 = (l1 != nullptr) ? l1->val : 0;
//             int n2 = (l2 != nullptr) ? l2->val : 0;
//             int sum = n1 + n2 + carry;

//             if(!head) {
//                 head = tail = new ListNode(sum % 10);
//             }
//             else {
//                 tail = tail->next = new ListNode(sum % 10);
//             }
//             carry = sum / 10;

//             if(l1) {
//                 l1 = l1->next;
//             }
//             if(l2) {
//                 l2 = l2->next;
//             }
//         }

//         if(carry) {
//             tail = tail->next = new ListNode(carry);
//         }

//         return head;
//     }
// };

//==========以上为历史解答===========
// class Solution {
// public:
//     ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
//         ListNode* head = new ListNode(0, l1);
//         ListNode* pre = head;
//         while(l1 && l2) {
//             pre = pre->next;
//             l1->val += l2->val;
//             l1 = l1->next;
//             l2 = l2->next;
//         }
//         if(!l1 && l2) {
//             pre->next = l2;
//         }
//         return head->next;
//     }
// };

// 没考虑到进位
class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* head = new ListNode(0, l1);
        ListNode* pre = head;
        int carry = 0;
        while(l1 && l2) {
            pre = pre->next;
            int sum = l1->val + l2->val + carry;
            carry = sum / 10;
            l1->val = sum % 10;
            l1 = l1->next;
            l2 = l2->next;
        }
        if(!l1) {
            while(l2) {
                int sum = l2->val + carry;
                carry = sum / 10;
                l2->val = sum % 10;
                pre = pre->next = l2;
                l2 = l2->next;
            }
            if(carry) {
                pre->next = new ListNode(1, nullptr);
            }
        }
        if(!l2) {
            while(l1) {
                int sum = l1->val + carry;
                carry = sum / 10;
                l1->val = sum % 10;
                pre = pre->next = l1;
                l1 = l1->next;
            }
            if(carry) {
                pre->next = new ListNode(1, nullptr);
            }
        }
        return head->next;
    }
};