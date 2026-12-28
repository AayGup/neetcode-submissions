class Solution {
public:
    bool isAnagram(string s, string t) {
        std::unordered_map<char, int> s_d;
        for (char ch: s){
            ++s_d[ch];
        }
        for (char ch: t){
            s_d[ch]--;
        }
        for (auto [key, val] : s_d){
            if (val !=0 ){
                return false;
            }
        }
        return true;
    }
};
