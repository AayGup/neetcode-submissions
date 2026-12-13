class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_dict = {}
        for s in strs:
            f = [0]*26
            for c in s:
                f[ord(c) - ord('a')] += 1
            key = ",".join(map(str, f))
            if key in str_dict.keys():
                str_dict[key].append(s)
            else:
                str_dict[key] = [s]
        return [k for k in str_dict.values()]