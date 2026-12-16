class Solution:

    '''
    if i == 0:
                longest[i] = s[i]
            
            if s[i + 1] == s[i]:
                longest[i] = s[:2]
                right = i + 2
            else:
                right = i + 1
            left = i - 1
    '''

    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        longest = ""
        for i in range(n):
            left = i - 1
            right = i + 1

            while left >= 0 and s[i] == s[left]:
                left -= 1
            while right < n and s[i] == s[right]:
                right += 1
            
            while left >= 0 and right < n and (s[left] == s[right]):
                left = left - 1
                right += 1
            
            if len(s[left + 1 : right]) > len(longest):
                longest = s[left + 1 : right]
        
        return longest