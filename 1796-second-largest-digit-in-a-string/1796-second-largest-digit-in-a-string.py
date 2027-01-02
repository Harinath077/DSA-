class Solution:
    # first = 7
    # second = 0
    # 077
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1
        for num in s:
            if num.isdigit():
                if int(num) > first:
                    second = first
                    first = int(num)
                elif int(num) > second and int(num) != first:
                    second = int(num)
        return -1 if second == first else second
