#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

Node* sub(Node* a, Node* b) {
    if(!a || !b) {
        return nullptr;
    }
    Node* pre = a;
    Node* ptr = b->next;

    while(ptr && pre->next) {
        while(pre->next && pre->next->data < ptr->data) {
            pre = pre->next;
        }

        if(pre->next->data == ptr->data) {
            Node* del = pre->next;
            pre->next = pre->next->next;
            delete del;
            pre = pre->next; // 只能写里面
        }
        ptr = ptr->next;
    }

    return a;
}