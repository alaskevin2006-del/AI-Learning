#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

bool getMax(Node* head, int& m) {
    Node* ptr = head->next;
    if(!ptr) {
        return false;
    }
    m = ptr->data;
    while(ptr) {
        if(ptr->data > m) {
            m = ptr->data;
        }
        ptr = ptr->next;
    }
    return true;
}