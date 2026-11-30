class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d = dict()

        for s in strs:
            k = str(sorted(s))

            if k in d:
                d[k].append(s)
            else:
                d[k] = [s]

        ans = list()
        
        for keys in d.keys():
            ans.append(d[keys])
        return ans
