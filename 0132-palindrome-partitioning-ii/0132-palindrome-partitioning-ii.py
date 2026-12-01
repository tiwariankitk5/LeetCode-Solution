class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        # dp[i] = min cuts needed for s[0...i]
        # Worst case: i cuts for a substring of length i + 1
        dp = list(range(n))
        
        def expand(left: int, right: int) -> None:
            while left >= 0 and right < n and s[left] == s[right]:
                new_cut = 0 if left == 0 else dp[left - 1] + 1
                if new_cut < dp[right]:
                    dp[right] = new_cut
                left -= 1
                right += 1
                
        for center in range(n):
            expand(center, center)      # Odd-length palindromes
            expand(center, center + 1)  # Even-length palindromes
            
        return dp[n - 1]