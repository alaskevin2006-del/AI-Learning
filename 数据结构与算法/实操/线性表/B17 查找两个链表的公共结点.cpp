#include <bits/stdc++.h>
using namespace std;

struct Node() {
    int data = 0;
    Node* next = nullptr;
    Node(int data = 0, Node* next = nullptr)
        : data(data), next(next){}
}

// 好像做过类似的，当时没想出来，我记得是用双指针定位
// 一个链把途径地址存到容器，另一个链遍历时与容器元素逐一比较，有点慢
// 两次遍历，补齐差距，第二遍两指针相遇
Node* search(Node* a, Node* b) {
    if(!a || !b) {
        return nullptr;
    }

    Node* pa = a->next;
    Node* pb = b->next;
    int la = 0;
    int lb = 0;
    while(pa) {
        la++;
        pa = pa->next;
    }
    while(pb) {
        lb++;
        pb = pb->next;
    }

    pa = a;
    pb = b;
    if(la < lb) {
        int s = lb - la;
        for(int i = 0 ; i < s ; i++) {
            pa = pa->next;
        }
    }
    else if(la > lb) {
        int s = la - lb;
        for(int i = 0 ; i < s ; i ++) {
            pb = pb->next;
        }
    }

    while(pa != pb) {
        // 无重合必在空指针处相遇
        pa = pa->next;
        pb = pb->next;
    }
    return pa;
}