/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */

// 试错
// class Solution {
// public:
//     ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {
//         if(headA->next == headB) {
//             return headB;
//         }
//         if(headB->next == headA) {
//             return headA;
//         }

//         vector<int> a;
//         ListNode* ptr = headA;
//         while(ptr->next != nullptr) {
//             a.push_back(ptr->val);
//             ptr = ptr->next;
//         }

//         ptr = headB;
//         sort(a.begin(), a.end());
//         int n = a.size();
//         while(ptr->next != nullptr) {
//             for(int i = 0 ; i < n ; i++) {
//                 if(ptr->val == a[i]) {
//                     return ptr;
//                 }
//             }
//         }
//         return nullptr;
//     }
// };

// A B 一起走到相同一个点
// class Solution {
// public:
//     ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {
//         ListNode* A = headA;
//         ListNode* B = headB;

//         while(A != B) {
//             A = (A != nullptr) ? A->next : headA;
//             B = (B != nullptr) ? B->next : headB;
//         }
//         return A;
//     }
// };

// 以上为历史解答
class Solution {
public:
    ListNode *getIntersectionNode(ListNode *headA, ListNode *headB) {
        ListNode* pa = headA;
        ListNode* pb = headB;
        while(pa && pb && pa != pb) {
            pa = pa->next;
            pb = pb->next;
        }
        if(!pa && !pb) {
            return nullptr;
        }
        if(pa == pb) {
            return pa;
        }
        if(!pa) {
            pa = headB;
            while(pb) {
                pa = pa->next;
                pb = pb->next;
            }
            pb = pa;
            pa = headA;
            while(pa != pb) {
                pa = pa->next;
                pb = pb->next;
            }
            return pa;
        }
        else if(!pb) {
            pb = headA;
            while(pa) {
                pa = pa->next;
                pb = pb->next;
            }
            pa = pb;
            pb = headB;
            while(pa != pb) {
                pa = pa->next;
                pb = pb->next;
            }
            return pa;
        }
        return nullptr;
    }
};