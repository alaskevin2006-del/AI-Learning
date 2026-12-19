#include <bits/stdc++.h>
using namespace std;

void move(vector<int>& v, int p) {
    if(p < 0) {
        return;
    }

    for(int i = 0 ; i < n ; i++) {
        int t = v[0];
        v.erase(v.begin());
        v.push_back(t);
    }
}