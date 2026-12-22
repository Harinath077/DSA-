class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # 1 hashing 
        freq = {}
        for char in s:
            if not char in freq:
                freq[char] = 0
            freq[char] += 1
        
        # sort that in descending order
        freq = sorted(freq.items(), key = lambda x : x[1])
        
        unique = len(freq)
        ans = 0
        if unique > k:
            n = unique - k
            for i in range(n):
                ans += freq[i][1]
                print(freq[i])
        return ans 