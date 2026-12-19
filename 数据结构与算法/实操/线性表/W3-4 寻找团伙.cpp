// #include<iostream>
// #include<cmath>
// using namespace std;

// void myPlus(int b[] , int a[] , int k){
//     for(int i = 1 ; i <= k ; i++){
//         if(b[i] == a[i]) b[i] = 0;
//         else b[i] = 1;
//     }
// }

// int main(){
//     int n = 0;
//     int k = 0;
//     cin >> n >> k;

//     int a[n+1][k+1];
//     for(int i = 0 ; i < n + 1 ; i++){
//         for(int j = 0 ; j < k + 1 ; j++){
//             a[i][j] = 0;
//         }
//     }

//     for(int i = 1 ; i <= n ; i++){
//         int num = 0;
//         cin >> num;
//         for(int j = 0 ; j < num ; j++){
//             int ability = 0;
//             cin >> ability;
//             a[i][ability] = 1;
//         }
//     }

//     long long weight[k+1];
//     weight[k] = 1;
//     for(int i = k-1 ; i > 0 ; i--){
//         weight[i] = weight[i+1] * 2;
//     }

//     long long ans = 0;

//     for(int mask = 0 ; mask < pow(2 , n) ; mask++){
//         long long score = 0;

//         int b[k+1];
//         for(int i = 0 ; i < k+1 ; i++){
//             b[i] = 0;
//         }

//         int temp = mask;
//         for(int i = 1 ; i <= n ; i++ , temp /= 2){
//             if(temp % 2 == 1){
//                 myPlus(b , a[i] , k);
//             }
//         }

//         for(int i = 1 ; i <= k ; i++){
//             score += weight[i] * b[i];
//         }
//         if(score > ans) ans = score;
//     }

//     cout << ans;
//     return 0;
// }


//========以上为历史作答，应该是AI写的===========

// #include <iostream>
// using namespace std;

// int main() {
//     int n = 0;
//     int k = 0;
//     cin >> n >> k;

//     int a[n+1][k+1] = {0};
//     int w[k+1];
//     for(int i = 1 ; i <= n ; i++) {
//         int cnt = 0;
//         cin >> cnt;
//         for(int j = 0 ; j < cnt ; j++) {
//             int x = 0;
//             cin >> x;
//             a[i][x] = 1;
//         }
//     }

//     w[1] = 1;
//     for(int i = 2 ; i <= k ; i++) {
//         w[i] = 2 * w[i-1];
//     }

//     for(int i = 1 ; i <= n ; i++) {
//         for(int j = 1 ; j <= k ; j++) {
//             a[i][0] += a[i][j] * w[j];
//         }
//     }
// }

// 经AI提示，可以看成二进制数的异或运算
// 找选法是困难的，小情况的最优不一定包含在大情况的最优，穷举法吧
// 经AI提示，可以用二进制数穷举所有选择组合

// #include <iostream>
// using namespace std;

// void myplus(int* x, int* y, int k) {
//     for(int i = 1 ; i <= k ; i++) {
//         *(x + i) = (*(x + i) + *(y + i)) % 2;
//     }
// }

// int main() {
//     int n = 0;
//     int k = 0;
//     cin >> n >> k;

//     int a[n+1][k+1] = {0};
//     for(int i = 1 ; i <= n ; i++) {
//         int cnt = 0;
//         cin >> cnt;
//         for(int j = 0 ; j < cnt ; j++) {
//             int x = 0;
//             cin >> x;
//             a[i][x] = 1;
//         }
//     }
//     for(int i = 1 ; i <= k ; i++) {
//         a[0][i] = 1;
//         a[0][0] = a[0][0] * 2 + a[0][i];
//     }

//     for(int i = 0 ; i <= n ; i++) {
//         a[i][0] = a[i][1];
//         for(int j = 2 ; j <= k ; j++) {
//             a[i][0] += a[i][0] * 2 + a[i][j];
//         }
//     }

//     int max = 0;
//     for(int i = 1 ; i <= a[0][0] ; i++) {
//         int m = i;
//         int b[k+1] = {0};
//         for(int j = 1 ; j <= n ; j++) {
//             if(m % 2 == 1) {
//                 myplus(b, a[j], k);
//             }
//             m /= 2;
//             if(m == 0) {
//                 break;
//             }
//         }

//         for(int j = 1 ; j <= k ; j++) {
//             b[0] = b[0] * 2 + b[j];
//         }
//         max = max > b[0] ? max : b[0];
//     }

//     cout << max << endl;
// }

// 与标准库撞名的报错
/*
error: reference to 'plus' is ambiguous
note: candidates are: 'template<class _Tp> struct std::plus'
note:                 'void plus(int*, int*, int)'
 */


// 时间复杂度爆炸了，AI说要用线性基，没学过这玩意，这玩意后面还是要继续巩固
// 贪心的基本思想需要掌握
// 卡住了，问题暂存

// 暴力穷举一定不可行，只能找最优方案，首先核心思路是保留高位
// 异或运算不难实现，是时间复杂度暴增的因素之一，因为他需要遍历，但穷举的因素更大
// 两个思路着手，一是主要从降低穷举带来的复杂度，这是主要因素，二是看看异或运算有没有降低复杂度的方式
// 若高位不会出现抵消情况，从高到低一个个选即可
// 高位出现抵消，必然要保留一个，因为低位全选都比一个高位小，但问题是删哪个不是现在能决定的，分叉太多且有不同类型的分叉情况，子问题与父问题关联，不能用递归
//要不逆向思维一下，我仍然穷举，但我不穷举组合，我从大到小穷举某个数能不能取到，一个是穷举个数减少，另一个是每次只需要判断这个取值能不能取到。
// 如何判断某个取值能不能取到呢，从高位开始选，如果会出现抵消的情况就列出所有可能分支，一旦遇到错误就退出分支，问题是怎么判断呢，不可能全部取异或运算啊