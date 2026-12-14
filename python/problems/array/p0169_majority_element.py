class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        threshold = len(nums) // 2
        counts: dict[int, int] = {}

        for num in nums:
            counts[num] = counts.get(num, 0) + 1
            if counts[num] > threshold:
                return num
        return -1


def majorityElement(self, nums: list[int]) -> int:
    candidate: int = 0
    count: int = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate
