class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        '''
        PREFIX: [1,2,4,6] -> append the first prefix = 1
                                = 1 * 1 = 1
        nums[0] = 1 -> prefix = 1 * 1(nums[0]) = 1 -> append to the list result
                                = 1 * 2 = 2
        nums[1] = 2 -> prefix = 1 * 2(nums[1]) = 2 -> append to the list result
                                = 2 * 4 = 8
        nums[2] = 4 -> prefix = 2 * 4(nums[2]) = 8 -> append to the list result
                                = 8 * 6 = 48
        result: res = [1,1,2,8]

        SUFFIX: [6,4,2,1] reverse loop ->res[i] = nums[3] * 8 = 1*8 = 8
                                        suffix = 1 * 6 = 6
                                        res[i] = nums[2] * 6 = 2*6 = 12
                                        suffix = 4 * 6 = 24
                                        res[i] = nums[1] * 12 = 24
                                        suffix = 24 * 2 = 48
                                        res[i] = nums[0] * 48 = 1 * 48 = 48
        result: res = [8,12,24,48]
        '''
        
        #initilize the prefix, suffix
        prefix = 1
        suffix = 1

        res = [] # create empty list

        # prefix
        for num in nums: #-> iterate the number in list nums
            res.append(prefix)
            
            prefix *= num
        
        # suffix
        for i in range(len(nums)-1, -1, -1):

            res[i] *= suffix # -> multiply list res with suffix

            suffix *= nums[i]
        
        return res # -> return new result