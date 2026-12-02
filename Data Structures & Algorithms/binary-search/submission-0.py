class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1  # Initialize our search boundaries

        while l <= r:  # Check every valid window, even a single element
            middle = (l + r) // 2  # Find the exact middle of the CURRENT window

            if nums[middle] == target:  # Success case
                return middle
            elif nums[middle] < target:
                l = middle + 1  # Eliminate the left half AND the middle element
            else:
                r = middle - 1  # Eliminate the right half AND the middle element

        return -1  # Target not found