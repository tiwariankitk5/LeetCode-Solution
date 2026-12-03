class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        count = 0
        current_sum = 0
        # Maps prefix_sum -> frequency of occurrence
        prefix_counts = {0: 1}
        
        for num in nums:
            current_sum += num
            
            # If (current_sum - k) exists, we found subarrays ending here with sum k
            if (current_sum - k) in prefix_counts:
                count += prefix_counts[current_sum - k]
                
            prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1
            
        return count