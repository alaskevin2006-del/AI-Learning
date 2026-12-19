#include <bits/stdc++.h>

class List {
    private:
        struct Node {
            int data = 0;
            Node* next = nullptr;
            Node(int data = 0 , Node* next = nullptr)
                :data(data), next(next){}
        }
        Node* head = nullptr;
    public:
        List() = default;
        ~List() {
            while(head != nullptr) {
                Node* nextNode = head->next;
                delete head;
                head = nextNode;
            }
        }
        void clear() {
            while(head != nullptr) {
                Node* nextNode = head->next;
                delete head;
                head = nextNode;
            }
        }
        int getLength() {
            int cnt = 0;
            Node* ptr = head;
            while(ptr != nullptr) {
                cnt++;
                ptr = ptr->next;
            }
            return cnt;
        }
        bool isEmpty() {
            return head != nullptr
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
            return 0;
        }
        int locate(int e) {
            Node* ptr = head;
            int i = 1;
            while(ptr != nullptr) {
                if(ptr->data == e) {
                    return i;
                }
                ptr = ptr->next;
                i++;
            }
            return 0;
        }
        // 与有头结点的有差异
        // 若引入哑元结点，本质上就是加了个头结点
        // 不加哑元结点
        bool insert(int i, int e) {
            if(i == 1) { // 首元结点单独处理
                head = new Node(e, head);
                return true;
            }
            // 其余与带头结点一致
            int j = 1;
            Node* ptr = head;
            while(j<i && ptr != nullptr) {
                j++;
                pre = pre->next;
                ptr = ptr->next;
            }
            if(j<i) {
                return false;
            }
            pre->next = new Node(e, ptr);
            return true;
        }
        bool del(int i) {
            if(head == nullptr) {
                return false;
            }
            // 首元结点单独处理
            if(i == 1) {
                Node* del = head;
                head = head->next;
                delete del;
                return true;
            }

            // 把首元结点当首个前驱，从位序2开始计数，其余与带头结点的一致
            Node* pre = head;
            int j = 2;
            while(pre->next != nullptr && j < i) {
                j++;
                pre = pre->next;
            }
            if(j<i) {
                return false;
            }
            Node* del = pre->next;
            pre->next = pre->next->next;
            delete del;
            return true;
        }
        // 顺位序-尾插法
        void create1(const List& list) {
            Node* p = list;
            if(head == nullptr) {
                head = new Node(p->data);
                p = p->next;
            }
            Node* pre = head;
            while(p != nullptr) {
                pre = pre->next = new Node(p->data);
                p = p->next;
            }
            // 除首元结点外都有前驱结点了
        }
        // 逆位序-头插法
        // 反倒不需要特别处理首元结点，首元结点最后插入，反而和其他结点无区别
        void create2(const List& list) {
            Node* p = list;
            while(p != nullptr) {
                head = new Node(p->data, head);
                p = p->next;
            }
        }
}
// 边界、变量更新、返回值这三个东西容易漏，需要一个人工保底机制