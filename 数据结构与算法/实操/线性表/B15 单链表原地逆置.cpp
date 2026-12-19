#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

Node* reverse(Node* l) {
    Node* head = new Node();
    while(l) {
        Node* t = l;
        l = l->next;
        t->next = head->next;
        head->next = t;
    }
    return head;
}