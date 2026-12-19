#include <bits/stdc++.h>

// 区别在于 ptr->next == head 为遍历终止条件，空表是head == rear
class List {
    private:
        struct Node {
            int data = 0;
            Node* next = nullptr;
            Node(int data = 0 , Node* next = nullptr)
                :data(data), next(next){}
        }
        Node* head = nullptr;
        Node* rear = nullptr;
    public:
        List() {
            head = rear = new Node();
            head->next = head; // 自指，无法在创建结点时指向创建结点的地址
        }
        ~List() {
            while(head->next != head) {
                Node* del = head;
                head = head->next;
                delete del;
            }
        }
        void clear() {
            // 长度信息好像在链表中用处不大
            while(head->next != head) {
                Node* del = head->next;
                head->next = head->next->next;
                delete del;
                rear = head
            }
        }
        int getLength() {
            // 此处对计数的思考有模糊
            int cnt = 0;
            Node* pre = head;
            while(pre->next != head) {
                cnt++;
                pre = pre->next;
            }
            return cnt;
        }
        bool isEmpty() {
            return head->next == head;
        }
        int getElem(int i) {
            int j = 1;
            Node* ptr = head->next;
            while(j < i && ptr != head) {
                j++;
                ptr = ptr->next;
            }
            if(j == i && ptr != head) {
                return ptr->data;
            }
            return 0;
        }
        int locate(int e) {
            Node* ptr = head->next;
            int i = 1;
            while(ptr != head) {
                if(ptr->data == e) {
                    return i;
                }
                ptr = ptr->next;
                i++;
            }
            return 0;
        }
        bool insert(int i, int e) {
            int j = 1;
            Node* pre = head;
            Node* ptr = head->next;
            while(j<i && ptr != head) {
                j++;
                pre = pre->next;
                ptr = ptr->next;
            }
            if(j < i) {
                return false;
            }
            pre->next = new Node(e, ptr);
            length++;
            return true;
        }
        bool del(int i) {
            Node* pre = head;
            int j = 1;
            while(pre->next != head && j < i) {
                j++;
                pre = pre->next;
            }
            if(pre->next == head) {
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
            Node* pre = head;
            while(p != nullptr) {
                pre = pre->next = new Node(p->data,head);
                rear = pre;
                p = p->next;
            }
        }
        // 逆位序-头插法
        void create2(const List& list) {
            Node* p = list;
            while(p != nullptr) {
                head->next = new Node(p->data, head->next);
                rear = rear->next;
                p = p->next;
            }
        }
}