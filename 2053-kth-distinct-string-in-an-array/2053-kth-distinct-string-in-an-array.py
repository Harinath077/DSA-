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
        for word in arr:
            freq[word] = freq.get(word, 0) + 1
        # sequntial traversal
        for word, cnt in freq.items():
            if cnt == 1:
                k -= 1
                if k == 0:
                    return word 
            
        return ""
                