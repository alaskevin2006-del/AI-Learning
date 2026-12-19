#include <bits/stdc++.h>
using namespace std;

struct Node {
    int val = 0;
    Node* prior = nullptr;
    Node* next = nullptr;
    Node(int val = 0, Node* prior = nullptr, Node* next = nullptr) 
        : val(val), prior(prior), next(next) {}
}

void swap(Node* head, Node* p, Node* q) {
    Node* pre = p->prior;
    Node* suc = q->next;
    pre->next = q;
    suc->prior = p;
    p->next = suc;
    p->prior = q;
    q->next = p;
    q->prior = pre;
}