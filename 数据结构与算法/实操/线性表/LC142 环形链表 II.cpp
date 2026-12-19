/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */

// 暴力遍历
// class Solution {
// public:
//     ListNode *detectCycle(ListNode *head) {
//         vector<ListNode*> list;
//         ListNode* ptr = head;
//         while(ptr) {
//             for(auto l : list) {
//                 if(l == ptr) {
//                     return l;
//                 }
//             }
//             list.push_back(ptr);
//             ptr = ptr->next;
//         }
//         return nullptr;
//     }
// };

// 快慢指针法
// class Solution {
// public:
//     ListNode *detectCycle(ListNode *head) {
//         if(head == nullptr || head->next == nullptr) {
//             return nullptr;
//         }

//         ListNode* fast = head;
//         ListNode* slow = head;

//         while(fast != nullptr && fast->next != nullptr){
//             fast = fast->next->next;
//             slow = slow->next;

//             if(fast == slow){
//                 ListNode* ptr = head;
//                 while(ptr != slow) {
//                     ptr = ptr->next;
//                     slow = slow->next;
//                 }
//                 return ptr;
//             }
//         }

//         return nullptr;
//     }
// };

//===========================以上为之前做的，现在无提示重做==============================
// 暴力遍历甚至都想不起来，现在思索一下快慢指针，只有个两倍步长的印象
class Solution {
public:
    ListNode *detectCycle(ListNode *head) {
        if(!head) {
            return nullptr;
        }
        ListNode* dummy = new ListNode(0, head);
        ListNode* f = dummy;
        ListNode* s = dummy;

        while(f && f->next) {
            f = f->next->next;
            s = s->next;

            if(f == s) {
                break;
            }
        }
        if(f == nullptr || f->next == nullptr) {
            return nullptr;
        }

        f = dummy;
        while(f != s) {
            f = f->next;
            s = s->next;
        }
        return f;
    }
};
// 注意力惊人，我现在仍然不会做，还得看完题解才会，根本想不到怎么构造啊，只能记住两倍步长现推