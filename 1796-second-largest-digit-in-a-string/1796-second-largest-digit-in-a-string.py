class Solution:

    def secondHighest(self, s: str) -> int:
       # frequency Array (Hashing)
        seen = [False] * 10

        for ch in s:
            if ch.isdigit():
                seen[int(ch)] += 1

        count = 0
        for num in range(9, -1, -1):
            if seen[num]:
                count += 1
                if count == 2:
                    return num
        return -1


