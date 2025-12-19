
# First Unique Character in a String
class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        from collections import Counter
        count=Counter(s)
        for i,ch in enumerate(s):
            if count[ch]==1:
               return i
        return -1
    # Find the Difference
    class Solution(object):
        def findTheDifference(self, s, t):
           res=0
           for ch in s:
               res^=ord(ch)
           for ch in t:
            res^=ord(ch)
           return chr(res)
    #Single number
    class Solution(object):
        def singleNumber(self, nums):
            res=0
            for i in nums:
                res=res^i
            return res
    #jewels and stones
    class Solution(object):
        def numJewelsInStones(self, jewels, stones):
            count=0
            for s in stones:
                if s in jewels:
                 count+=1
            return count
    #find the highest Altitude
    class Solution(object):
        def largestAltitude(self, gain):
            temp=0
            high_altitude=0
            for i in gain:
                temp+=i
                if(high_altitude<temp):
                    high_altitude=temp
            return high_altitude
    #plus one
    class Solution(object):
        def plusOne(self, digits):
           n=len(digits)
           for i in range(n-1,-1,-1):
               if digits[i]<9:
                   digits[i]+=1
                   return digits
               else:
                     digits[i]=0
           return [1]+digits
    #max consecutive number
    class Solution(object):
        def findMaxConsecutiveOnes(self, nums):
            count=0
            max=0
            for i in nums:
                if i==1:
                  count+=1
                  if count>max:
                    max=count
            else:
                count=0
            return max
    #contains duplicate
    class Solution(object):
        def containsDuplicate(self, nums):
            return len(nums)!=len(set(nums))
    #intersection of two arrays
    class Solution(object):
        def intersection(self, nums1, nums2):
            return list(set(nums1).intersection(set(nums2)))
    #squares of the sorted array
    class Solution(object):
        def sortedSquares(self, nums):
            sq=[]
            for i in nums:
              sq.append(i*i)
              sq.sort()
            return sq
    #running sumof 1d array
    class Solution(object):
        def runningSum(self, nums):
          result=[]
          total=0
          for i in nums:
             total+=i
             result.append(total)
          return result
#Palindrome Number

class Solution:
    def isPalindrome(self, x: int) -> bool:
        return str(x) == str(x)[::-1]
# Fizz Buzz

class Solution:
    def fizzBuzz(self, n: int):
        res = []
        for i in range(1, n+1):
            if i % 15 == 0:
                res.append("FizzBuzz")
            elif i % 3 == 0:
                res.append("Fizz")
            elif i % 5 == 0:
                res.append("Buzz")
            else:
                res.append(str(i))
        return res
#number of steps to reduce a number
# class Solution:
#     def numberOfSteps(self, num: int) -> int:
#         steps = 0
#         while num > 0:
#             if num % 2 == 0:
#                 num //= 2
#             else:
#                 num -= 1
#             steps += 1
#         return steps
#defanging an IP address
    # class Solution(object):
    #     def defangIPaddr(self, address):
    #      return address.replace(".","[.]")
#add digits
        
    #     class Solution(object):
    #         def addDigits(self, num):
    #             while num>=10:
    #                 s=0
    #                 for d in str(num):
    #                     s+=int(d)
    #                 num=s
                # return num
 #build array from permutation           
# class Solution(object):
#     def buildArray(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: List[int]
#         """
#         ans=[]
#         for i in range(len(nums)):
#             ans.append(nums[nums[i]])
#         return ans
#to lower case
# class Solution(object):
#     def toLowerCase(self, s):
#         """
#         :type s: str
#         :rtype: str
#         """
#         return s.lower()
#find numbers with even digits
class Solution(object):
    def findNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        for n in nums:
            if len(str(n))%2==0:
                count+=1
        return count
#kids with the greatest number of candies
import numpy as np
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        arr=np.array(candies)
        max_candies=arr.max()
        x=(arr+extraCandies)>=max_candies
        return x.tolist()
#Range Sum Query - Immutable
class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.prefix=[0]
        for num in nums:
            self.prefix.append(self.prefix[-1]+num)

    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        return self.prefix[right+1]-self.prefix[left]
        
        
     