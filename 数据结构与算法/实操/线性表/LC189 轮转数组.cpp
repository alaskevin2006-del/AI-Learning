// 暴力模拟-超时
// class Solution {
// public:
//     void rotate(vector<int>& nums, int k) {
//         int n = nums.size();
//         k /= n;
//         for(int i = 0 ; i < k ; i++) {
//             int t = nums[n-1];
//             for(int j = n - 1 ; j > 0 ; j--) {
//                 nums[j] = nums[j-1];
//             }
//             nums[0] = t;
//         }
//     }
// };

// 找数组储存
// class Solution {
// public:
//     void rotate(vector<int>& nums, int k) {
//         int n = nums.size();
//         k %= n;
//         if (k == 0) return;

//         vector<int> t(n);
//         for (int i = 0; i < k; ++i) {
//             t[i] = nums[n - k + i];
//         }
//         for (int i = k; i < n; ++i) {
//             t[i] = nums[i - k];
//         }
//         nums = std::move(t);
//     }
// };

// 数组翻转
// class Solution {
// public:
//     void reverse(vector<int>& nums, int s, int e) {
//         while(s < e) {
//             int t = nums[s];
//             nums[s] = nums[e];
//             nums[e] = t;
//             s++;
//             e--;
//         }
//     }
//     void rotate(vector<int>& nums, int k) {
//         int n = nums.size();
//         k %= n;
//         if (k == 0) return;

//         reverse(nums, 0,n-k-1);
//         reverse(nums, n-k, n-1);
//         reverse(nums, 0, n-1);
//     }
// };

//==========以上为历史作答==========
// 直接用链表是最方便的
// class Solution {
// public:
//     void rotate(vector<int>& nums, int k) {
//         int n = nums.size();
//         k %= n;

//         nums.insert(nums.begin(), nums.end()-k, nums.end());
//         nums.erase(nums.end()-n+k, nums.end());
//     }
// };
// 说是会引起迭代器失效，不理解

class Solution {
public:
    void rotate(vector<int>& nums, int k) {
        int n = nums.size();
        k %= n;

        vector<int> tail(nums.end()-k, nums.end());
        nums.insert(nums.begin(), tail.begin(), tail.end());
        nums.erase(nums.begin()+n, nums.end());
    }
};