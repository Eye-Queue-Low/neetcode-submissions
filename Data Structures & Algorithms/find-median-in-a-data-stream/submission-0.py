class MedianFinder:

    def __init__(self):
        self.arr = []
        self.median = None

    def addNum(self, num: int) -> None:
        arr = self.arr
        arr.append(num)
        arr = sorted(arr)
        self.arr = arr

    def findMedian(self) -> float:
        arr = self.arr
        n = len(arr)

        if n == 0:
            return None
        mid = n // 2
        if n % 2 == 1:
            return arr[mid]
        return (arr[mid-1] + arr[mid]) / 2