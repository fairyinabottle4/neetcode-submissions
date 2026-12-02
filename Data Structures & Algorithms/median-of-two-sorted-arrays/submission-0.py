class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        total = len(nums1) + len(nums2)
        half = total // 2

        # We make a very important assumption that A will always be shorter than B
        if len(B) < len(A):
            A,B = B,A
        
        # these are pointers for A 
        l, r = 0, len(A) - 1

        while True:
            i = (l + r) // 2 # Pointer for A to determine how many numbers from A to take
            j = half - i - 2 # Pointer for B 

            # If it goes out of bounds, we set it to -infinity on the left and infinity on the right. This works because we are only using these values for comparison, seen in the next step
            A_Left = A[i] if i >= 0 else float("-infinity")
            A_Right = A[i + 1] if (i + 1) < len(A) else float("infinity")
            B_Left = B[j] if j >= 0 else float("-infinity")
            B_Right = B[j + 1] if (j + 1) < len(B) else float("infinity")

            # This condition is satisfied if the partition is correct. It means that we can confidently find the accurate median value
            if A_Left <= B_Right and B_Left <= A_Right:
                # if the total length is odd
                if total % 2:
                    return min(A_Right, B_Right)
                return (max(A_Left, B_Left) + min(A_Right, B_Right)) / 2
            elif A_Left > B_Right:
                r = i - 1 # Find a better partition by moving r to the left
            else:
                l = i + 1 # Find a better partition by moving l to the right
