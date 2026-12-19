#include <bits/stdc++.h>
using namespace std;

vector<int> sum(vector<int> a, vector<int> b) {
    vector<int> s;
    int la = a.size();
    int lb = b.size();
    int len = la <= lb ? la : lb;

    for(int i = 0 ; i < len ; i++) {
        s[i] = a[i] + b[i];
    }

    if(la < lb) {
        s.insert(s.begin() + len, b.begin() + len, b.end());
    }
    else {
        s.insert(s.begin() + len, a.begin() + len, a.end());
    }

    return s;
}