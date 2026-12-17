class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n=len(arr)
        right_max=-1
        for i in range(n-1,-1,-1):
            new_max=max(right_max,arr[i])
            arr[i]=right_max
            right_max=new_max
        return arr
        