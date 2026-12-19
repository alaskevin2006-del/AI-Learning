#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

// 一开始想的是存到容器里随机存取，后面经过AI提示可以让快指针先走k步，双指针需要巩固一下。
Node* search(Node* l, int k) {
    Node* f = l;
    Node* s = l;

    for(int i = 0 ; i < k ; i++) {
        f = f->next;
        if(!f) {
            return nullptr;
        }
    }

    while(f) {
        s = s->next;
        f = f->next;
    }
    return s;
}