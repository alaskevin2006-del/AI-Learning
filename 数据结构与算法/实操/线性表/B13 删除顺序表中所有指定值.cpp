#include <bits/stdc++.h>
using namespace std;

void del(vector<int>& v, int x) {
    for(auto it = v.begin() ; it < v.end() ;) {
        if(*it == x) {
            v.erase(it);
        }
        else {
            it++;
        }
    }
}