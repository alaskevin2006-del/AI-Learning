// #include<iostream>
// #include<vector>
// #include<map>
// using namespace std;

// int main(){
//     int n = 0;
//     int q = 0;
//     cin >> n >> q;
    
//     vector<map<int, int>> cabinet(n+1);

//     for(int i = 0 ; i < q ; i++){
//         int op = 0;
//         cin >> op;
//         if(op == 1){
//             int x = 0;
//             int y = 0;
//             int k = 0;
//             cin >> x >> y >> k;
//             cabinet[x][y] = k;
//         }
//         else if(op == 2){
//             int x = 0;
//             int y = 0;
//             cin >> x >> y;
//             cout << cabinet[x][y] << endl;
//         }
//     }

//     return 0;
// }

//========以上为历史实现=====
// 忘了map的用法，向量套向量算了

// #include <iostream>
// #include <vector>
// using namespace std;

// int main() {
//     int n = 0;
//     cin >> n;
//     int q = 0;
//     cin >> q;

//     // 预留容量的内容需要复习
//     vector<vector<int>> v(n, vector<int>(n));

//     for(int id = 0 ; id < q ; id++) {
//         int op = 0;
//         cin >> op;
//         if(op == 1) {
//             int i = 0;
//             int j = 0;
//             int k = 0;
//             cin >> i >> j >> k;
//             v[i-1][j-1] = k;
//         }
//         else if(op == 2) {
//             int i = 0;
//             int j = 0;
//             cin >> i >> j;
//             cout << v[i-1][j-1] << endl;
//         }
//     }

//     return 0;
// }

// 内存炸了，可以用结构体
// #include <iostream>
// #include <vector>
// using namespace std;

// struct slot {
//     int id = 0;
//     int val = 0;
// };

// int main() {
//     int n = 0;
//     cin >> n;
//     int q = 0;
//     cin >> q;

//     // 预留容量的内容需要复习
//     vector<slot> v(n);

//     for(int id = 0 ; id < q ; id++) {
//         int op = 0;
//         cin >> op;
//         if(op == 1) {
//             int i = 0;
//             int j = 0;
//             int k = 0;
//             cin >> i >> j >> k;
//             v[i-1][j-1] = k;
//         }
//         else if(op == 2) {
//             int i = 0;
//             int j = 0;
//             cin >> i >> j;
//             cout << v[i-1][j-1] << endl;
//         }
//     }

//     return 0;
// }

// 老实用map吧， 我好像不能用结构体模拟map的功能

#include <iostream>
#include <map>
#include <vector>
using namespace std;

int main() {
    int n = 0;
    int q = 0;
    cin >> n >> q;

    vector<map<int,int>> v(n);

    for(int i = 0 ; i < q ; i++) {
        int op = 0;
        cin >> op;
        if(op == 1) {
            int i = 0;
            int j = 0;
            int k = 0;
            cin >> i >> j >> k;
            v[i-1][j] = k;    // 如何保证已经初始化了呢
        }
        else if(op == 2) {
            int i = 0;
            int j = 0;
            cin >> i >> j;
            cout << v[i-1][j] << endl;
        }
    }
    return 0;
}
// i从0开始，这种问题真的很烦人