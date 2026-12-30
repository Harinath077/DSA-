from collections import Counter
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
        freq = Counter(arr)
        # sequntial traversal
        for word, cnt in freq.items():
            if cnt == 1:
                k -= 1
                if k == 0:
                    return word 
            
        return ""
                