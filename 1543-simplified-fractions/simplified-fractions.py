
class Solution:
    def simplifiedFractions(self, n: int) -> List[str]:
        result = []

        for d in range(2, n + 1):
            for n in range(1, d):
                if math.gcd(n, d) == 1:
                    result.append(f"{n}/{d}")

        return result