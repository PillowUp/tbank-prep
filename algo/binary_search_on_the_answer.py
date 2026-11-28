class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        L =1
        R = max(piles)
        while L < R:
            mid = (L+R)//2
            hours = sum((p + mid - 1) // mid for p in piles)
            if hours <= h:
                R = mid
            else:
                L = mid + 1 
        return L