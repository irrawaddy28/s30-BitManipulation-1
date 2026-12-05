'''
260 Single Number III
https://leetcode.com/problems/single-number-iii/description/

Given an integer array nums, in which exactly two elements appear only once and all the other elements appear exactly twice. Find the two elements that appear only once. You can return the answer in any order.

You must write an algorithm that runs in linear runtime complexity and uses only constant extra space.

Example 1:
Input: nums = [1,2,1,3,2,5]
Output: [3,5]
Explanation:  [5, 3] is also a valid answer.

Example 2:
Input: nums = [-1,0]
Output: [-1,0]

Example 3:
Input: nums = [0,1]
Output: [1,0]

Constraints:
2 <= nums.length <= 3 * 104
-2^31 <= nums[i] <= 2^31 - 1
Each integer in nums will appear twice, only two integers will appear once.

Solution:
1. Hash map
We count each number using a HashMap to track frequency. Then we loop through the map to find numbers that appear only once. We return the two such numbers we find in an array.
Time: O(N), Space: O(N)

2. XOR
Three key properties required to solve this problem:
1. XORin an array of nums removes the duplicates.
E.g. 2 ^ 3 ^ 4 ^ 5 ^ 2 ^ 4 = 3 ^ 5  (since 2 and 4 are duplicates)

2. A number x ANDed with its 2's complement (-x) isolates its lowest set bit (the rightmost 1 in its binary form)
E.g.
     5 (0101)
  & -5 (1011)
  =  1 (0001)

    6 (0110)
 & -6 (1010)
  = 2 (0010)

    16 (0001 0000)
 & -16 (1111 0000)
  = 16 (0001 0000)

Tirck to check if an integer is a power of 2:
This is the exact property used in programming to check if a positive integer x is a power of two:(x & -x) == x

3. XORing an array of numbers encodes all the unique numbers (Assume only two unique numbers). Call this as xor1.
If bitmask = xor1 & (-xor1), then bitmask ANDed with each of the two unique numbers will result in only one non-zero number. The result for the other unique number will be 0.
That is,
bitmask && num1 = 0
bitmask && num2 != 0

OR

bitmask && num2 = 0
bitmask && num1 != 0


Step 1: First, we XOR all numbers in the nums array. This cancels out duplicate numbers resulting in a value comprising of the XORs of the two unique numbers. Let's call this xor1

Step 2: Compute bitmask
bitmask = xor1 and (-xor1) (bitwise and of number and its 2's complement)

Property of bitmask number:
If num1 and num2 are numbers that occur only once in nums array, then
bitmask && num1 = 0
bitmask && num2 != 0
Hence, one of the numbers which when bitwise and-ed with bitmask will result in a non-zero value. We can use this as a filter to pick up one of the unique nos.

Step 3: XOR only those nos. in the nums array for which bitmask & num != 0. Call this filtered XOR as xor2. At this point, xor2 should contain one of the unique nos. XORing xor2 with xor1 retrieves the other unique number
https://youtu.be/vaueyO4VXgI?t=2380 - https://youtu.be/vaueyO4VXgI?t=3181 (dry run)
Time: O(N), Space: O(1)

'''
from typing import List

def singleNumber_Hash(nums: List[int]) -> List[int]:
        map = {}
        for num in nums:
            map[num] = map.get(num, 0) + 1

        result = []
        for key in map:
            if map[key] == 1:
                result.append(key)

        return result

def singleNumber_XOR(nums: List[int]) -> List[int]:
    xor1 = 0
    for num in nums:
        xor1 = xor1 ^ num

    # Compute bitmask (-xor1 is the 2's complement of xor1)
    bitmask = xor1 & (-xor1)

    # Property of bitmask number:
    # If num1 and num2 are numbers that occur only once in nums array, then
    # bitmask && num1 = 0
    # bitmask && num2 != 0
    # Hence, one of the numbers will result in non-zero.

    # Now, XOR all those nos. in the nums array for which bitmask & num != 0
    xor2 = 0
    for num in nums:
         # using bitmask, filter in elements which occur only once
         # some numbers which occur twice could be filtered in
        if bitmask & num != 0:
            xor2 = xor2 ^ num

    # At this point, xor2 should be identical to the number (say num2) which
    # occured only once. Also, xor1 contains both num1 and num2
    # Thus, xor2 ^ xor1 = num2 ^ num1 ^ num2 = num1  ... which retrieves the
    # other number num1
    result = [xor2, xor2 ^ xor1]
    return result

def run_tests():
    tests  = [([1,2,1,3,2,5], [3,5]), ([-1,0], [-1,0]),
              ([0,1], [0,1]), ([9,2,7,5,9,7], [2,5]),
              ([-1139700704,-1653765433], [-1139700704,-1653765433]),
    ]
    for test in tests:
        nums, ans = test[0], test[1]
        print(f"\nnums = {nums}")
        for method in ['hash', 'xor']:
            if method == 'hash':
                result = singleNumber_Hash(nums)
            elif method == 'xor':
                result = singleNumber_XOR(nums)
            print(f"Method {method}: result = {result}")
            passed = (sorted(ans) == sorted(result))
            assert passed == True, f"Test case failed"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()