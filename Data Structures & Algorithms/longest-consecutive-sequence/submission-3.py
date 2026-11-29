class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        '''
        [2,3,4,5,10,20]
        '''
        
        longest = 0

        for n in nums: #iterate the list of nums
            if n - 1 not in numSet: # -> Check if there's any first sequence
                length = 0
                while n + length in numSet:
                    length += 1
                
                longest = max(length, longest) #-> (4,0)
        return longest
