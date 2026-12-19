#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

Node* merge(Node* la, Node* lb) {
    if(!la) {
        return lb;
    }
    if(!lb) {
        return la;
    }
    Node* a = la;
    Node* b = lb;
    Node* head = new Node();
    Node* ptr = head;
    while(a->next != nullptr && b->next != nullptr) {
        if(a->data <= b->data) {
            ptr = ptr->next = a->next;
            a->next = a->next->next;
        }
        else {
            ptr = ptr->next = b->next;
            b->next = b->next->next;
        }
    }

    if(!a) {
        ptr->next = b;
    }
    else {
        ptr->next = a;
    }

    delete la;
    delete lb;
    return head;
}