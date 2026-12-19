// #include<iostream>
// using namespace std;

// struct Node{
//     int id = 0;
//     Node* next = nullptr;
// };

// int main(){
//     int n = 0;
//     int m = 0;
//     cin >> n >> m;

//     Node* head = new Node;
//     Node* pre = head;
//     for(int i = 0 ; i < n ; i++){
//         pre->id = i+1;
//         if(i == n-1){
//             pre->next = head;
//             break;
//         }
//         pre->next = new Node;
//         pre = pre->next;
//     }

//     while(pre->next != pre){
//         for(int i = 0 ; i < m - 1 ; i++){
//             pre = pre->next;
//         }
//         cout << pre->next->id << ' ';
//         Node* temp = pre->next;
//         pre->next = temp->next;
//         delete temp;
//         n--;
//     }
//     cout << pre->id << endl;
//     delete pre;
// }

// 以上为历史作答

// #include <iostream>
// using namespace std;

// struct Node {
//     int val = 0;
//     Node* next = nullptr;
//     Node(int val = 0, Node* next = nullptr) : val(val), next(next) {}
// };

// int main() {
//     int n = 0;
//     int m = 0;
//     cin >> n >> m;

//     Node* head = new Node(1);
//     Node* pre = head;
//     for(int i = 2 ; i <= n ; i++) {
//         pre = pre->next = new Node(i);
//     }
//     pre->next = head;

//     head = new Node();
//     Node* ptr = head;
//     while(pre) {
//         for(int i = 0 ; i < m - 1 ; i++) {
//             pre = pre->next;
//         }
//         Node* t = pre->next;
//         pre->next = pre->next->next;
//         ptr = ptr->next = t;
//     }

//     ptr = head->next;
//     while(ptr) {
//         cout << ptr->val << ' ';
//         delete head;
//         head = ptr;
//         ptr = ptr->next;
//     }
// }


// 错的好，发现死循环，pre永远不可能出去
#include <iostream>
using namespace std;

struct Node {
    int val = 0;
    Node* next = nullptr;
    Node(int val = 0, Node* next = nullptr) : val(val), next(next) {}
};

int main() {
    int n = 0;
    int m = 0;
    cin >> n >> m;

    Node* head = new Node(1);
    Node* pre = head;
    for(int i = 2 ; i <= n ; i++) {
        pre = pre->next = new Node(i);
    }
    pre->next = head;

    head = new Node();
    Node* ptr = head;
    while(pre) {
        for(int i = 0 ; i < m - 1 ; i++) {
            pre = pre->next;
        }
        if(pre->next == pre) {
            pre->next = nullptr;
            ptr = ptr->next = pre;
            break;
        }
        Node* t = pre->next;
        pre->next = pre->next->next;
        ptr = ptr->next = t;
        ptr->next = nullptr;    // 之前忘了置空
    }

    ptr = head->next;
    while(ptr) {
        cout << ptr->val << ' ';
        delete head;
        head = ptr;
        ptr = ptr->next;
    }
}