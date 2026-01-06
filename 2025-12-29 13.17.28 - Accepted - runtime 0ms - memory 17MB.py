class Solution:
    def longestDecomposition(self, text: str) -> int:
        # Greedy approach: try to find smallest matching prefix and suffix
        n = len(text)
        left = 0
        right = n - 1
        count = 0
        left_str = ""
        right_str = ""
        
        while left < right:
            left_str += text[left]
            right_str = text[right] + right_str
            
            if left_str == right_str:
                count += 2
                left_str = ""
                right_str = ""
            
            left += 1
            right -= 1
        
        # Handle middle part
        if left == right or left_str:
            count += 1
        
        return count