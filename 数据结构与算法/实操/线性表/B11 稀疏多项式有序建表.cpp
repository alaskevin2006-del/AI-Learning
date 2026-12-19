#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int a = 0; // 指数
    int b = 0; // 系数
    Node* next = nullptr;
    Node(int a = 0, int b = 0, Node* next = nullptr)
        : a(a), b(b), next(next){}
}

Node* create(vector<pair<int,int>> in) {
    Node* head = Node();

    for(auto it : in) {
        Node* pre = head;
        while(pre->next && pre->next->b < it.second()) {
            pre = pre->next;
        }
        if(pre->next == nullptr) {
            pre->next = new Node(it.second() , it.first());
        }
        else {
            int s = pre->next->b + it.first();
            if(a == 0) {
                Node* del = pre->next;
                pre->next = pre->next->next;
                delete del;
            }
            else {
                pre->next->b = s;
            }
        }
    }
    return head;
}