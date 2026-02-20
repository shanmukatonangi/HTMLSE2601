# from collections import Counter
# def max_sum_distinct_subarray(nums, k):
#     freq = Counter()
#     left = 0
#     curr_sum = 0
#     max_sum = 0

#     for right in range(len(nums)):

#         # Add right element
#         freq[nums[right]] += 1
#         print(freq)
#         curr_sum += nums[right]

#         # If window too big
#         if right - left + 1 > k:
#             freq[nums[left]] -= 1
#             curr_sum -= nums[left]

#             if freq[nums[left]] == 0:
#                 del freq[nums[left]]

#             left += 1

#         # If window size exactly k
#         if right - left + 1 == k:
#             print("passed")

#             if len(freq) == k:
#                 print("passed2")
#                 max_sum = max(max_sum, curr_sum)

#     return max_sum

# print(max_sum_distinct_subarray([1,2,3,4,3],3))

# def has_duplicate(nums):
#     seen = {}

#     for num in nums:
#         if num in seen:
#             return True
#         seen[num] = 1

#     return False


# print(has_duplicate([1,2,3,1]))

# def max_sum_distinct_subarray(nums, k):
#     freq = {}
#     left = 0
#     curr_sum = 0
#     max_sum = 0

#     for right in range(len(nums)):

#         # Add new element
#         freq[nums[right]] = freq.get(nums[right], 0) + 1
#         curr_sum += nums[right]

#         # If window size > k, shrink
#         if right - left + 1 > k:
#             freq[nums[left]] -= 1
#             curr_sum -= nums[left]

#             if freq[nums[left]] == 0:
#                 del freq[nums[left]]

#             left += 1

#         # If window size == k, check distinct
#         if right - left + 1 == k:
#             if len(freq) == k:
#                 max_sum = max(max_sum, curr_sum)

#     return max_sum
# print(max_sum_distinct_subarray([1,2,3,4,3],3))


def longest_unique_substring(s: str) -> int:
    last_seen = {}
    start = 0
    max_len = 0

    for end, ch in enumerate(s):

        if ch in last_seen :
            start = last_seen[ch] + 1

        last_seen[ch] = end
        max_len = max(max_len, end - start + 1)

    return max_len


print(longest_unique_substring("abbb"))