class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_dict = {}
        for s in strs:
            f = [0]*26
            vals = [ord(c) - ord('a') for c in s]
            for i in vals:
                f[i] += 1
            key = ",".join(map(str, f))
            if key in str_dict.keys():
                str_dict[key].append(s)
            else:
                str_dict[key] = [s]
        return [k for k in str_dict.values()]