#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

Node* merge(Node* a, Node* b) {
    Node* head = a->next;
    a->next = b->next;
    b->next = head;
    return b;
}