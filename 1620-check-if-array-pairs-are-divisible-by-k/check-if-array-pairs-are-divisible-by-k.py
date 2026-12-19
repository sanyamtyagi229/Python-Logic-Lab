class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        freq = [0] * k

        for x in arr:
            rem = ((x % k) + k) % k
            freq[rem] += 1
        if freq[0] % 2 != 0:
            return False
        for i in range(1, (k // 2) + 1):
            if i == k - i:
                if freq[i] % 2 != 0:
                    return False
            elif freq[i] != freq[k - i]:
                return False

        return True