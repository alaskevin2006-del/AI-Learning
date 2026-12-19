// 快速统计区间和的一个思路是前缀和
// 前缀和的更新比较麻烦
// #include<iostream>
// using namespace std;

// int main(){
//     int n = 0;
//     int m = 0;
//     cin >> n >> m;

//     int a[n+1];
//     a[0] = 0;
//     for(int i = 1 ; i <= n ; i++){
//         cin >> a[i];
//     }
    
//     int sum[n+1];
//     sum[0] = 0;
//     for(int i = 1 ; i <= n ; i++) {
//         sum[i] = sum[i-1] + a[i];
//     }

//     for(int i = 0 ; i < m ; i ++){
//         int op = 0;
//         cin >> op;

//         if(op == 1){
//             int x = 0;
//             int k = 0;
//             cin >> x >> k;
//             if(a[x] + k < 0) {
//                 continue;
//             }

//             a[x] += k;
//             for(int j = x ; j <= n ; j++) {
//                 sum[j] += k;    // 溢出风险，换数据类型
//             }
//         }

//         else if(op == 2){
//             int x = 0;
//             int y = 0;
//             cin >> x >> y;
//             if(x < 1 || x > n || y < 1 || y > n || x > y) { // 边界校验之前有遗漏
//                 continue;
//             }
//             cout << sum[y] - sum[x-1] << endl;
//         }
//     }
// }

// 纯粹的前缀和时间复杂度爆炸
// 不用前缀和用最朴素的方法时间复杂度主要由求和决定，用了前缀和之后仍然超时因为前缀和更新占据主要因素
// 说明对数组的反复遍历是问题所在，能否分段存储，用计组当中字扩展或者缓存块的思路来做呢
// 原始数据更新不占复杂度，可以直接更新不用管。前缀和可以按需更新，要会访问到更新位置的时候再更新，使用缓存的解决思路
// 或者原始数据和原始前缀和数组不变，引入一个新的数组来存储改变，然后输出的时候就是综合原始数据和改变量，好像无法避免遍历，要避免遍历也很麻烦

// 想法总结
// 想法1（分段/块）：按块存块和，修改O(1)、查询O(√n) ——可行，比前缀和好，但非最优
// 想法2（按需更新前缀和）：改动先记下、查询时再补 ——不可行，后缀更新迟早要补，总代价不降
// 想法3（原始不变+增量数组综合）：方向对，但增量须用树状数组存才能把综合从O(n)降到O(log n)

// 分块
#include<iostream>
#include<cmath>
using namespace std;

int main(){
    int n = 0;
    int m = 0;
    cin >> n >> m;

    long long a[n+1];
    a[0] = 0;
    for(int i = 1 ; i <= n ; i++){
        cin >> a[i];
    }

    int blocksize = (int)sqrt(n); // 每块大小
    int blocklen = n / blocksize; // 一共多少块
    if(n % blocksize > 0) {
        blocklen++;
    }

    long long b[blocklen][blocksize+1] = {0};
    for(int i = 1 ; i <= n ; i++) {
        // 边界情况的处理要巩固
        int id = (i-1) / blocksize;
        int pos = (i-1) % blocksize + 1;
        b[id][pos] = b[id][pos-1] + a[i];
    }

    for(int i = 0 ; i < m ; i ++){
        int op = 0;
        cin >> op;

        if(op == 1){
            int x = 0;
            long long k = 0;
            cin >> x >> k;
            // 允许负数个金币，之前以为不行，但题目其实也没有说清楚
            int id = (x-1) / blocksize;
            int pos = (x-1) % blocksize + 1;
            for(int j = pos ; j <= blocksize ; j++) {
                b[id][j] += k;
            }
        }

        else if(op == 2){
            int x = 0;
            int y = 0;
            cin >> x >> y;
            if(x < 1 || x > n || y < 1 || y > n || x > y) {
                continue;
            }

            int idx = (x-1) / blocksize;
            int idy = (y-1) / blocksize;
            int posx = (x-1) % blocksize + 1;
            int posy = (y-1) % blocksize + 1;
            long long sum = 0;

            // 同块的问题没有考虑到
            if(idx == idy) {
                cout << b[idy][posy] - b[idx][posx-1] << endl;
                continue;
            }
            for(int j = idx + 1 ; j < idy ; j++) {
                sum += b[j][blocksize];
            }
            sum += (b[idx][blocksize] - b[idx][posx-1]);
            sum += b[idy][posy];
            cout << sum << endl;
        }
    }
}
// 不会访问到残余空间
// 同块的问题没有考虑到
// 数据溢出问题要注意，大大数据出错小数据没错时，考虑溢出问题

// 没理解树状数组怎么按照二进制切的，先放放吧