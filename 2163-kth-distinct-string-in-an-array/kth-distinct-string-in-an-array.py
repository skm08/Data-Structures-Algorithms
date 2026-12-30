class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        arr3 = Counter(arr)
        arr2 = [s for s in arr if arr3[s] == 1]
        return arr2[k-1] if k <= len(arr2) else ""