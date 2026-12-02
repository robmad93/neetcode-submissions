class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        pairs = {} # Stores {number : last seen index}
        for i, num in enumerate(nums):
            if num in pairs and i - pairs[num] <= k:
                return True
            
            pairs[num] = i
        return False
        

        

                