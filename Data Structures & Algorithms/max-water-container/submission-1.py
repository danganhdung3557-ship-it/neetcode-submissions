class Solution:
    def maxArea(self, heights: List[int]) -> int:

        '''
        1. why did they minus 1 in width 7-1=6
        2. why did they take height min(7,6 )=6?
        '''
        #define left and right
        l, r = 0, len(heights) - 1

        #sqre result
        square = []
        
        while l <= r:

            #find the length of the bottle
            length = r - l # 7 - 1 = 6

            #find the width of the bottle
            width = min(heights[l], heights[r]) # (7, 6) -> 7

            #if the left of the bottle < right of the bottle
            if heights[l] < heights[r]: # 1 < 6
                l += 1
            else:
                r -= 1

            square.append(length*width) #square = [7, 36, 15]
            #result
        res = max(square) #-> 36

        return res



        