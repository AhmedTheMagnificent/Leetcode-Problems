class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        arr = Counter(arr)
        arr = [key for key, value in arr.items() if value == 1]
        return "" if len(arr) < k else arr[k - 1]