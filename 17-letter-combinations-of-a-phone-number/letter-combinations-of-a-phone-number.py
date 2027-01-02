class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        dic = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        if not digits:
            return []

        ans = []
        subset = []

        def backtrack(i: int) -> None:
            if i == len(digits):
                ans.append("".join(subset))
                return
            for x in dic[digits[i]]:
                subset.append(x)
                backtrack(i + 1)
                subset.pop()

        backtrack(0)
        return ans