class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        """
        We want nlogn so mergesort can work.

        5, 2, 3, 1 > Divide & conquer approach
            > [5, 2], [3, 1]
                > [2, 5], [1, 3]

                > [2, 5], [1, 3]
                    > Two pointer technique, one pointer at each list.
        """

        def merge(arr: list, L: int, M: int, R: int):
            left, right = arr[L:M+1], arr[M+1:R+1]
            i, j, k = L, 0, 0

            while j < len(left) and k < len(right):
                if left[j] <= right[k]:
                    arr[i] = left[j]
                    j += 1
                else:
                    arr[i] = right[k]
                    k += 1
                i += 1
            
            while j < len(left):
                nums[i] = left[j]
                j += 1
                i += 1
            
            while k < len(right):
                nums[i] = right[k]
                k += 1
                i += 1
            
            return arr
 
        def mergeSort(arr, l, r):
            if l == r: # Our arr size is 1
                return arr
            
            m = (l + r) // 2
            mergeSort(arr, l, m)
            mergeSort(arr, m+1, r)
            merge(arr, l, m, r)
            return arr
        

        return mergeSort(nums, 0, len(nums)-1)



