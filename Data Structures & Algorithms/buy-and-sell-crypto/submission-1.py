class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        '''
        //return maximum profit that you can achieve
        //you may choose a single day to buy one NeetCoin and choose different day in the future to sell it
        //You may choose to not make any transactions -> return max profit = 0

        -> dynamic programming

        [10,1,5,6,7,1]: 
        * you choose none -> max profit: 0
        * if you choose 1 -> buy price[1], sell price[4] -> 7 - 1 = 6


        '''

        #initilize the index of left and right price
        left = 0
        right = 1

        max_profit = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]

                #find the max profit
                max_profit = max(max_profit, profit)
            #if left price > right price
            else:
                left = right
            
            right += 1
        return max_profit
        