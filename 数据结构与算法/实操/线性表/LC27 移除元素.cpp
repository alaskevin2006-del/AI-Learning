class Solution {
public:
    int removeElement(vector<int>& nums, int val) {
        for(auto it = nums.begin() ; it < nums.end() ;) {
            if(val == *it) {
                nums.erase(it);
            }
            else {
                it++;
            }
        }
        return nums.size();
    }
};
// 题解双指针就是脱裤子放屁