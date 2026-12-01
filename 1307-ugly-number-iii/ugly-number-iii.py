class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return (x // math.gcd(x, y)) * y

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def count(num: int) -> int:
            return (
                (num // a) + (num // b) + (num // c)
                - (num // ab) - (num // ac) - (num // bc)
                + (num // abc)
            )

        low, high = 1, 2_000_000_000
        ans = high

        while low <= high:
            mid = low + (high - low) // 2
            if count(mid) >= n:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans