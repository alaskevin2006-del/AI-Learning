#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

void del(Node* head, int a, int b) {
    if(!head) return;
    Node* pre = head;
    while(pre->next) {
        if(pre->next->data >= b) {
            break;
        }
        if(pre->next->data >= a) {
            Node* p = pre->next;
            pre->next = pre->next->next;
            delete p;
        }
        else {
            pre = pre->next;
        }
    }
}