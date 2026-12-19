// class Solution {
// public:
//     void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
//         auto p = nums1.begin();
//         for(auto it = nums2.begin() ; it < nums2.end() ; it++) {
//             while(p != nums1.end() && *p < *it) {
//                 p++;
//             }
//             nums1.insert(p, *it);
//             p++;
//         }
//     }
// };

// 未考虑到容器大小并不是有效元素数
class Solution {
public:
    void merge(vector<int>& nums1, int m, vector<int>& nums2, int n) {
        int p = 0;
        for(int i = 0 ; i < n ; i++) {
            while(p < m && nums1[p] < nums2[i]) {
                p++;
            }
            nums1.insert(nums1.begin() + p, nums2[i]);
            p++;
            m++;
        }
        nums1.erase(nums1.begin() + m , nums1.end());
    }
};