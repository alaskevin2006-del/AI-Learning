#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

// 头插法即可，这样打的就在前面了
Node* merge(Node* a, Node* b) {
    if(!a || !b) {
        return nullptr;
    }

    Node* head = new Node();
    while(a->next != nullptr && b->next != nullptr) {
        if(a->next->data <= b->next->data) {
            Node* t = a->next;
            a->next = a->next->next;
            t->next = head->next;
            head->next = t;
        }
        else {
            Node* t = b->next;
            b->next = b->next->next;
            t->next = head->next;
            head->next = t;
        }
    }
    if(a->next == nullptr) {
        Node* t = b->next;
        b->next = b->next->next;
        t->next = head->next;
        head->next = t;
    }
    else {
        Node* t = a->next;
        a->next = a->next->next;
        t->next = head->next;
        head->next = t;
    }

    return head;
}