class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary to store {number: index}
        seen_numbers = {} 
        
        for index, num in enumerate(nums):
            need = target - num
            
            # Did we see the number we need earlier in the list?
            if need in seen_numbers:
                # We found a match! Return the index of the needed number, and our current index
                return [seen_numbers[need], index]
            
            # If not, save the current number and its index into our dictionary for later
            seen_numbers[num] = index
            
        return []