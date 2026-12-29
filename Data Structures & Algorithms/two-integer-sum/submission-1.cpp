class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        std::unordered_map<int, int> positions;

        for (int index = 0; index < static_cast<int>(nums.size()); ++index) {
            int num = nums[index];
            int complement = target - num;

            if (positions.count(complement)>0){
                return {positions[complement],index};
            }
            positions[num] = index;
        }

        return {};
    }
};
