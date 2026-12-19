#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

void function(Node* head, Node& pos, Node& neg) {
    Node* p = &pos;
    Node* q = &neg;
    while(head->next) {
        if(head->next->data > 0) {
            p->next = head->next;
            head->next = head->next->next;
        }
        else {
            q->next = head->next;
            head->next = head->next->next;
        }
    }
    delete head;
}