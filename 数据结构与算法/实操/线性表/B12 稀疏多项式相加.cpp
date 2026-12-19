#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int a = 0; // 指数
    int b = 0; // 系数
    Node* next = nullptr;
    Node(int a = 0, int b = 0, Node* next = nullptr)
        : a(a), b(b), next(next){}
}

// 本质是有序链表合并+去0，和前面求交集差集的思路也有类似
Node* merge(Node* a, Node* b) {
    if(!a || !b) {
        return nullptr;
    }

    Node* pa = a;
    Node* pb = b;
    while(pa->next && pb->next) {
        while(pa->next && pa->next->a < pb->next->a) {
            pa = pa->next;
        }

        if(pa->next->a == pb->next->a) {
            int s = pa->next->b + pb->next->b;
            if(s == 0) {
                Node* del = pa->next;
                pa->next = pa->next->next;
                delete del;
            }
            Node* del = pb->next;
            pb->next = pb->next->next;
            delete del;
        }
    }

    return a;
}