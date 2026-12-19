#include<iostream>
#include<vector>
using namespace std;

int main() {
    int n = 0;
    cin >> n;
    vector<int> v;
    for(int i = 0 ; i < n ;i++) {
        int x = 0;
        cin >> x;
        v.push_back(x);
        // cin >> v[i];是错误的，因为未初始化呢
    }

    for(auto it = v.begin() + 1; it < v.end() ;) {
        if(*it == *(it-1)) {
            v.erase(it);
        }
        else {
            it++;
        }
    }

    int size = v.size();
    for(int i = 0 ; i < size ; i++) {
        cout << v[i] << ' ';
    }
    cout << endl;
}