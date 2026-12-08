import math

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        current_index = 0
        nums_clone = nums.copy()

        output = []

        while current_index < len(nums): # 0 < 4
            # left right method
            nums[current_index] = 1 # Input: nums = [1,2,4,6] 

            temporary_answer = math.prod(nums) # 48, 

            output.append(temporary_answer) # 48, 

            nums = nums_clone.copy()

            current_index += 1 

        return output


            



            

            


