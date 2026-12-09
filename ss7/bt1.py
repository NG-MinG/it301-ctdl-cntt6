# https://leetcode.com/problems/create-target-array-in-the-given-order/
class Solution(object):
    def createTargetArray(self, nums, index):
        target = [0] * len(nums)
        for i in range (len(index)):
            number = nums[i]
            for j in range(len(target)-1, index[i], -1):
                target[j] = target[j-1]
            target[index[i]] = number
        return target
        