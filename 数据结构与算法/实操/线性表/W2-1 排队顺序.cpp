#include <iostream>
using namespace std;

int main() {
    int n = 0;
    cin >> n;

    int a[n];
    for(int i = 0 ; i < n ; i++) {
        cin >>a[i];
    }

    int f = 0;
    cin >> f;

    int b[n];
    b[0] = f;
    for(int i = 1 ; i < n ; i++) {
        int id = b[i-1] - 1;
        b[i] = a[id];
    }

    for(int i = 0 ; i < n ; i++) {
        cout << b[i] << ' ';
    }

    cout << endl;
}