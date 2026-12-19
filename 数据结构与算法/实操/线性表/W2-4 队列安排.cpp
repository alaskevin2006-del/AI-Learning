// #include<iostream>
// using namespace std;

// struct Node{
//     int id = 0;
//     Node* next = nullptr;
//     Node(int id , Node* next):id(id),next(next){}
// };

// void insert(Node** head , int k , int p , int i){
//     if(p != 0 && p != 1) return;
    
//     if(p == 0){
//         if((*head)->id == k){
//             Node* ptr = *head;
//             *head = new Node(i,ptr);
//             return;
//         }
//         Node* pre = *head;
//         while(pre->next != nullptr){
//             if(pre->next->id == k){
//                 Node* ptr = pre->next;
//                 pre->next = new Node(i,ptr);
//                 return;
//             }
//             pre = pre->next;
//         }
//     }

//     if(p == 1){
//         Node* ptr = *head;
//         while(ptr != nullptr){
//             if(ptr->id == k){
//                 ptr->next = new Node(i , ptr->next);
//                 return;
//             }
//             ptr = ptr->next;
//         }
//     }
// }

// void remove(Node** head , int x){
//     Node* pre = new Node(0 , *head);
//     Node* ptr = pre;

//     while(pre->next != nullptr){
//         if(pre->next->id == x){
//             Node* temp = pre->next;
//             pre->next = temp->next;
//             delete temp;
//             break;
//         }
//         pre = pre->next;
//     }

//     *head = ptr->next;
//     delete ptr;
// }

// void print(Node* head){
//     Node* ptr = head;
//     while(ptr != nullptr){
//         cout << ptr->id << ' ';
//         ptr = ptr->next;
//     }
//     cout << endl;
// }

// void del(Node** head){
//     Node* pre = new Node(0 , *head);
//     while(pre->next != nullptr){
//         Node* temp = pre->next;
//         pre->next = temp->next;
//         delete temp;
//     }
//     delete pre;
// }

// int main(){
//     int N = 0;
//     cin >> N;

//     Node* head = new Node(1 , nullptr);

//     for(int i = 0 ; i < N - 1 ; i++){
//         int k = 0;
//         int p = 0;
//         cin >> k >> p;
//         insert(&head , k , p , i+2);
//     }

//     int M = 0;
//     cin >> M;
//     for(int i = 0 ; i < M ; i++){
//         int x = 0;
//         cin >> x;
//         remove(&head , x);
//     }

//     print(head);
//     del(&head);
//     return 0;
// }

//========= 上面为历史作答==========
#include<iostream>
#include<vector>
using namespace std;

int main() {
    int n = 0;
    cin >> n;

    vector<int> v;
    v.push_back(1);
    for(int i = 2 ; i <= n ; i++) {
        int k = 0;
        int p = 0;
        cin >> k >> p;

        int id = 0;
        for(int j = 0 ; j < (int)v.size() ; j++) {
            if(v[j] == k) {
                id = j;
                break;
            }
        }

        if(p == 0) {
            v.insert(v.begin() + id, i);
        }
        else {
            v.insert(v.begin() + id + 1, i);
        }
    }

    int m = 0;
    cin >> m;
    for(int i = 0 ; i < m ; i++) {
        int x = 0;
        cin >> x;

        int id = -1;
        for(int j = 0 ; j < v.size() ; j++) {
            if(v[j] == x) {
                id = j;
            }
        }
        if(id < 0) {
            continue;
        }
        v.erase(v.begin() + id);
    }

    for(int i = 0 ; i < v.size() ; i++) {
        cout << v[i] << ' ';
    }
    cout << endl;
}