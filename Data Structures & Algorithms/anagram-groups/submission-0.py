class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # dict of lists and print hte value of the List
        freq = {}
        ans=[]
        for i in strs:
            x="".join(sorted(i))
            if x not in freq:
                freq[x] = [i]
            else:
                freq[x].append(i)
        for i in freq.values():
            ans.append(i)
        return ans