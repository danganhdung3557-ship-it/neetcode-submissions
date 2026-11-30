class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        '''
        palindrome is a rows that be able to read (from left to right) or (from right to left)
        it would have a same meaning
        

        1. read from left to right -> left = 0, read from right to left -> right = len(s) - 1

        2. Read from left to right -> while left < right:
        '''

        #state the left and right
        left = 0
        right = len(s) - 1

        #check whether letter in s is a aplhanumeric
        while left < right: #-> while True
            while left < right and not s[left].isalnum():
                left += 1
            
            while left < right and not s[right].isalnum():
                right -= 1

            if s[right].lower() != s[left].lower():
                return False

            left += 1
            right -= 1
        
        return True
        




    
