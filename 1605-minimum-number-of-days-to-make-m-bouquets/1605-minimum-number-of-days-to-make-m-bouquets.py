class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
      n =  len(bloomDay)

      if m * k > n:
        return -1

      left = min(bloomDay)
      right = max(bloomDay)

      while left < right :
        mid = (left + right ) // 2

        bqt = 0
        flr = 0

        for day in bloomDay:
            if day <= mid:
                flr += 1

                if flr == k:
                    bqt += 1
                    flr = 0
            else:
                flr = 0
        if bqt >= m:
            right = mid 
        else:
            left = mid + 1
      return left