import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute LCMs once outside the binary search loop
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)
        
        def count_ugly(x: int) -> int:
            return (
                (x // a) + (x // b) + (x // c)
                - (x // ab) - (x // bc) - (x // ac)
                + (x // abc)
            )
        
        left, right = 1, 2 * 10**9
        while left < right:
            mid = left + (right - left) // 2
            if count_ugly(mid) < n:
                left = mid + 1
            else:
                right = mid
                
        return left