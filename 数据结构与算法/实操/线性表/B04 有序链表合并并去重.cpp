#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

Node* merge(Node* a, Node* b) {
    if(!a && !a->next) {
        return b;
    }
    if(!b && !b->next) {
        return a;
    }
    
    Node* head = nullptr;
    if(a->next->data <= b->next->data) {
        head = a;
        a = a->next->next;
        Node* del = b;
        b = b->next;
        delete del;
    }
    else {
        head = b;
        b = b->next->next;
        Node* del = a;
        a = a->next;
        delete del;
    }

    Node* ptr = head->next;
    while(a != nullptr && b != nullptr) {
        if(ptr->data == a->data) {
            Node* del = a;
            a= a->next;
            delete del;
        }
        if(ptr->data == b->data) {
            Node* del = b;
            b = b->next;
            delete del;
        }

        if(a->data <= b->data) {
            ptr = ptr->next = a;
            a = a->next;
        }
        else {
            ptr = ptr->next = b;
            b = b->next;
        }
    }

    if(!a) {
        ptr = ptr->next = b;
    }
    else {
        ptr = ptr->next = a;
    }

    return head;
}