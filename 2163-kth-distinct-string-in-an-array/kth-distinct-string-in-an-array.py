class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic = {}
        for x in arr:
            if x in dic:
                dic[x] += 1
            else:
                dic[x] = 1

        count = 0
        for x, c in dic.items():
            if c == 1:
                count += 1
                if count == k:
                    return x

        return ""