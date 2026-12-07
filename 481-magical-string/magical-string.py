class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 0:
            return 0

        s = [1, 2, 2]
        i = 2
        next_num = 1

        while len(s) < n:
            count = s[i]

            for _ in range(count):
                s.append(next_num)

            if next_num == 1:
                next_num = 2
            else:
                next_num = 1

            i += 1

        ones_count = 0
        for idx in range(n):
            if s[idx] == 1:
                ones_count += 1

        return ones_count