#include <bits/stdc++.h>
using namespace std;

vector<int> merge(vector<int>& a, vector<int>& b) {
    // begin是否需要做空表校验先
    auto i = a.begin();
    auto j = b.begin();

    vector<int> m;
    while(i!=a.end()&&j!=b.end()) {
        if(*i <= *j) {
            m.push_back(*i);
            i++;
        }
    }
    if(i == a.end()) {
        m.insert(m.end(), j, b.end());
    }
    else {
        m.insert(m.end(), i, a.end());
    }

    return m;
}