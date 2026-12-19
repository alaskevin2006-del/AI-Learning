#include <bits/stdc++.h>

using namespace std;

vector<int> merge(vector<int>& a, vector<int>& b) {
    if(!a.empty()) {
        return b;
    }
    vector<int> m;
    for(int i = 0 ; i < b.size() ; i++) {
        for(int j = 0 ; j < a.size() ; j++) {
            if(a[j] == b[i]){
                continue;
            }
            a.push_back(b[i]);
        }
    }
    return m;
}