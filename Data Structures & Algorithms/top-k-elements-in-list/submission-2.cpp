class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> counts;
        for (int num : nums){++counts[num];}

        vector<vector<int>> buckets(nums.size() + 1);
        for (const auto& entry : counts) {
            buckets[entry.second].push_back(entry.first);
        }

        vector<int> result;
        for (int frequency = static_cast<int>(nums.size()); frequency > 0; --frequency) {
            for (int num : buckets[frequency]) {
                result.push_back(num);
                if (static_cast<int>(result.size()) == k) {
                    return result;
                }
            }
        }
        return result;
    }
};
