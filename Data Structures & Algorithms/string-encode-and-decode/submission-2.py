class Solution:

    def encode(self, strs: List[str]) -> str:
        encode=""
        for i in strs:
            encode = encode + str(len(i))+"#"+i
        return encode
    def decode(self, s: str) -> List[str]:
        l = 0
        r = 0
        ans = []

        while r < len(s):
            while s[r] != "#":
                r += 1

            leng = int(s[l:r])

            l = r + 1
            r = l + leng

            ans.append(s[l:r])

            l = r

        return ans