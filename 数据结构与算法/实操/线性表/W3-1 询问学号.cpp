#include<iostream>
using namespace std;

int main(){
    int n = 0;
    int m = 0;
    cin >> n >> m;

    int a[n];
    for(int i = 0 ; i < n ; i++){
        cin >> a[i];
    }

    for(int i = 0 ; i < m ; i++){
        int x = 0;
        cin >> x;
        cout << a[x-1] << endl;
    }
    return 0;
}
// 这题我没写，我直接把之前的答案复制过来，太简单了