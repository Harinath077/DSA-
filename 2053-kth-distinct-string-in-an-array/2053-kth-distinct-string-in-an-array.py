class Solution:
    """  
    just do the frequency
    if k == element : 
        the sequential traverse with k counter and return k distinct
    else
        return " "

    """
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        # freq
        freq = {}
        for char in arr:
            freq[char] = freq.get(char, 0) + 1
        # sequntial traversal
        for key, val in freq.items():
            if val == 1:
                k -= 1
            if k == 0:
                return key
            
        return ""
                