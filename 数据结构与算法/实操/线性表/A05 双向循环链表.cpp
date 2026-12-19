#include <bits/stdc++.h>

class List {
    private:
        struct Node {
            int data = 0;
            Node* next = nullptr;
            Node* prior = nullptr;
            Node(int data = 0 , Node* next = nullptr, prior = nullptr)
                :data(data), next(next), prior(prior){}
        }
        Node* head = nullptr;
    public:
        List() {
            head = new Node();
        }
        ~List() {
            while(head != nullptr) {
                Node* nextNode = head->next;
                delete head;
                head = nextNode;
            }
        }
        void clear() {
            while(head->next != nullptr) {
                Node* del = head->next;
                head->next = head->next->next;
                delete del;
            }
        }
        int getLength() {
            Node* ptr = head->next;
            int cnt = 0;
            while(ptr != nullptr) {
                cnt++;
                ptr = ptr->next;
            }
        }
        bool isEmpty() {
            return head->next != nullptr;
        }
        int getElem(int i) {
            int j = 1;
            Node* ptr = head->next;
            while(j < i && ptr != nullptr) {
                j++;
                ptr = ptr->next;
            }
            if(j == i && ptr != nullptr) {
                return ptr->data;
            }
            else {
                return 0;
            }
        }
        int locate(int e) {
            Node* ptr = head->next;
            int i = 1;
            while(ptr != nullptr) {
                if(ptr->data == e) {
                    return i;
                }
                ptr = ptr->next;
                i++;
            } // 计数器更新思路
            return 0;
        }
        bool insert(int i, int e) {
            int j = 1;
            Node* pre = head;
            Node* ptr = head->next;
            while(j<i && ptr != nullptr) {
                j++;
                pre = pre->next;
                ptr = ptr->next;
            }
            if(ptr == nullptr) {
                return false;
            }
            pre->next = new Node(e, ptr, pre);
            pre->next->next->prior = pre->next;
            return true;
        }
        bool del(int i) {
            Node* pre = head;
            int j = 1;
            while(pre->next != nullptr && j < i) {
                j++;
                pre = pre->next;
            }
            if(pre->next == nullptr) {
                return false;
            }
            Node* del = pre->next;
            pre->next = pre->next->next;
            pre->next->prior = pre;
            delete del;
            return true;
        }
        // 顺位序-尾插法
        void create1(const List& list) {
            Node* p = list;
            Node* pre = head;
            while(p != nullptr) {
                pre = pre->next = new Node(p->data, nullptr, pre);
                p = p->next;
            }
        }
        // 逆位序-头插法
        void create2(const List& list) {
            Node* p = list;
            while(p != nullptr) {
                head->next = new Node(p->data, head->next, head);
                p = p->next;
            }
        }
}