class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_dict = defaultdict(list)
        for s in strs:
            key = ''.join(sorted(s))
            str_dict[key].append(s)
        return list(str_dict.values())
        # str_dict = defaultdict(list)
        # for s in strs:
        #     f = [0]*26
        #     for c in s:
        #         f[ord(c) - ord('a')] += 1
        #     str_dict[tuple(f)].append(s)
        # return [k for k in str_dict.values()]