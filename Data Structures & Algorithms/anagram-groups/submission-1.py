class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_dict = {}
        for i,s in enumerate(strs):
            f = [0]*26
            vals = [ord(c) - ord('a') for c in s]
            # print(vals)
            for j in vals:
                f[j] += 1
            # print(f)
            key = ",".join(map(str, f))
            # print(key)
            if key in str_dict.keys():
                str_dict[key].append(s)
            else:
                str_dict[key] = [s]
        return [k for k in str_dict.values()]