class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        '''
        // Note that: index1 and index2 cannot be equal
        // therefore you may not use the same element twice
        // that is sorted in non-decreasing order
        // they add up to a given target number [target]
        // return indices (1-indexed) of two numbers.

        -> two pointers methods.
        '''

        #define left and right
        l, r = 0, len(numbers) - 1

        while l <= r:
            if numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                return [l+1, r+1]
