class Solution {
public:
    bool isAnagram(string s, string t) {
        std::unordered_map<char, int> s_d, t_d;
        for (char ch: s){
            ++s_d[ch];
        }
        for (char ch: t){
            ++t_d[ch];
        }

        return s_d == t_d;
    }
};
