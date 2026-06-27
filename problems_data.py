PROBLEMS = [
    {
        "title": "Two Sum",
        "difficulty": "Easy",
        "topic": "Array",
        "description": (
            "Given an array of integers nums and an integer target, "
            "return indices of the two numbers such that they add up to target."
        ),
        "example_input": "nums = [2,7,11,15], target = 9",
        "example_output": "[0, 1]",
        "explanation": "Because nums[0] + nums[1] == 9, we return [0, 1].",
        "constraints": "2 <= nums.length <= 10^4",
        "function_name": "twoSum",
        "sample_input": "[2,7,11,15],9",
        "sample_output": "[0, 1]",
        "hidden_testcases": [
            [[2, 7, 11, 15], 9, [0, 1]],
            [[3, 2, 4], 6, [1, 2]],
            [[3, 3], 6, [0, 1]],
        ],
        "starter_code": (
            "def twoSum(nums, target):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Reverse String",
        "difficulty": "Easy",
        "topic": "String",
        "description": "Write a function that reverses a string.",
        "example_input": 's = "hello"',
        "example_output": '"olleh"',
        "explanation": "Reverse every character in the string.",
        "constraints": "1 <= s.length <= 10^5",
        "function_name": "reverseString",
        "sample_input": '"hello"',
        "sample_output": '"olleh"',
        "hidden_testcases": [
            ["hello", "olleh"],
            ["world", "dlrow"],
            ["python", "nohtyp"],
        ],
        "starter_code": (
            "def reverseString(s):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Valid Parentheses",
        "difficulty": "Medium",
        "topic": "Stack",
        "description": (
            "Given a string s containing just the characters '(', ')', '{', '}', "
            "'[' and ']', determine if the input string is valid."
        ),
        "example_input": 's = "()[]{}"',
        "example_output": "true",
        "explanation": "Every opening bracket has a matching closing bracket.",
        "constraints": "1 <= s.length <= 10^4",
        "function_name": "isValid",
        "sample_input": '"()[]{}"',
        "sample_output": "True",
        "hidden_testcases": [
            ["()", True],
            ["([)]", False],
            ["()[]{}", True],
            ["{[]}", True],
        ],
        "starter_code": (
            "def isValid(s):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Valid Palindrome",
        "difficulty": "Easy",
        "topic": "String",
        "description": (
            "A phrase is a palindrome if, after converting to lowercase and "
            "removing all non-alphanumeric characters, it reads the same "
            "forward and backward."
        ),
        "example_input": 's = "A man, a plan, a canal: Panama"',
        "example_output": "true",
        "explanation": '"amanaplanacanalpanama" is a palindrome.',
        "constraints": "1 <= s.length <= 2 * 10^5",
        "function_name": "isPalindrome",
        "sample_input": '"A man, a plan, a canal: Panama"',
        "sample_output": "True",
        "hidden_testcases": [
            ["A man, a plan, a canal: Panama", True],
            ["race a car", False],
            [" ", True],
        ],
        "starter_code": (
            "def isPalindrome(s):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Best Time to Buy and Sell Stock",
        "difficulty": "Easy",
        "topic": "Array",
        "description": (
            "You are given an array prices where prices[i] is the price of a "
            "given stock on the ith day. Return the maximum profit you can "
            "achieve from one transaction."
        ),
        "example_input": "prices = [7,1,5,3,6,4]",
        "example_output": "5",
        "explanation": "Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 5.",
        "constraints": "1 <= prices.length <= 10^5",
        "function_name": "maxProfit",
        "sample_input": "[7,1,5,3,6,4]",
        "sample_output": "5",
        "hidden_testcases": [
            [[7, 1, 5, 3, 6, 4], 5],
            [[7, 6, 4, 3, 1], 0],
            [[2, 4, 1], 2],
        ],
        "starter_code": (
            "def maxProfit(prices):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Contains Duplicate",
        "difficulty": "Easy",
        "topic": "Array",
        "description": "Given an integer array nums, return true if any value appears at least twice.",
        "example_input": "nums = [1,2,3,1]",
        "example_output": "true",
        "explanation": "1 appears at index 0 and 3.",
        "constraints": "1 <= nums.length <= 10^5",
        "function_name": "containsDuplicate",
        "sample_input": "[1,2,3,1]",
        "sample_output": "True",
        "hidden_testcases": [
            [[1, 2, 3, 1], True],
            [[1, 2, 3, 4], False],
            [[1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True],
        ],
        "starter_code": (
            "def containsDuplicate(nums):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Valid Anagram",
        "difficulty": "Easy",
        "topic": "String",
        "description": "Given two strings s and t, return true if t is an anagram of s.",
        "example_input": 's = "anagram", t = "nagaram"',
        "example_output": "true",
        "explanation": "Both strings contain the same characters.",
        "constraints": "1 <= s.length, t.length <= 5 * 10^4",
        "function_name": "isAnagram",
        "sample_input": '"anagram","nagaram"',
        "sample_output": "True",
        "hidden_testcases": [
            ["anagram", "nagaram", True],
            ["rat", "car", False],
            ["a", "a", True],
        ],
        "starter_code": (
            "def isAnagram(s, t):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Climbing Stairs",
        "difficulty": "Easy",
        "topic": "Dynamic Programming",
        "description": (
            "You are climbing a staircase. It takes n steps to reach the top. "
            "Each time you can climb 1 or 2 steps. In how many distinct ways "
            "can you climb to the top?"
        ),
        "example_input": "n = 3",
        "example_output": "3",
        "explanation": "There are three ways: 1+1+1, 1+2, and 2+1.",
        "constraints": "1 <= n <= 45",
        "function_name": "climbStairs",
        "sample_input": "3",
        "sample_output": "3",
        "hidden_testcases": [
            [2, 2],
            [3, 3],
            [5, 8],
        ],
        "starter_code": (
            "def climbStairs(n):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Binary Search",
        "difficulty": "Easy",
        "topic": "Binary Search",
        "description": (
            "Given an array of integers nums which is sorted in ascending order, "
            "and an integer target, write a function to search target in nums. "
            "If target exists, return its index. Otherwise, return -1."
        ),
        "example_input": "nums = [-1,0,3,5,9,12], target = 9",
        "example_output": "4",
        "explanation": "9 exists in nums and its index is 4.",
        "constraints": "1 <= nums.length <= 10^4",
        "function_name": "search",
        "sample_input": "[-1,0,3,5,9,12],9",
        "sample_output": "4",
        "hidden_testcases": [
            [[-1, 0, 3, 5, 9, 12], 9, 4],
            [[-1, 0, 3, 5, 9, 12], 2, -1],
            [[5], 5, 0],
        ],
        "starter_code": (
            "def search(nums, target):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Move Zeroes",
        "difficulty": "Easy",
        "topic": "Array",
        "description": (
            "Given an integer array nums, move all 0's to the end of it "
            "while maintaining the relative order of the non-zero elements. "
            "Return the modified array."
        ),
        "example_input": "nums = [0,1,0,3,12]",
        "example_output": "[1,3,12,0,0]",
        "explanation": "All zeros are moved to the end.",
        "constraints": "1 <= nums.length <= 10^4",
        "function_name": "moveZeroes",
        "sample_input": "[0,1,0,3,12]",
        "sample_output": "[1, 3, 12, 0, 0]",
        "hidden_testcases": [
            [[0, 1, 0, 3, 12], [1, 3, 12, 0, 0]],
            [[0], [0]],
            [[1, 2, 3], [1, 2, 3]],
        ],
        "starter_code": (
            "def moveZeroes(nums):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Single Number",
        "difficulty": "Easy",
        "topic": "Array",
        "description": (
            "Given a non-empty array of integers nums, every element appears "
            "twice except for one. Find that single one."
        ),
        "example_input": "nums = [2,2,1]",
        "example_output": "1",
        "explanation": "1 appears once, all others appear twice.",
        "constraints": "1 <= nums.length <= 3 * 10^4",
        "function_name": "singleNumber",
        "sample_input": "[2,2,1]",
        "sample_output": "1",
        "hidden_testcases": [
            [[2, 2, 1], 1],
            [[4, 1, 2, 1, 2], 4],
            [[1], 1],
        ],
        "starter_code": (
            "def singleNumber(nums):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Palindrome Number",
        "difficulty": "Easy",
        "topic": "Math",
        "description": "Given an integer x, return true if x is a palindrome, and false otherwise.",
        "example_input": "x = 121",
        "example_output": "true",
        "explanation": "121 reads as 121 from left to right and right to left.",
        "constraints": "-2^31 <= x <= 2^31 - 1",
        "function_name": "isPalindromeNumber",
        "sample_input": "121",
        "sample_output": "True",
        "hidden_testcases": [
            [121, True],
            [-121, False],
            [10, False],
        ],
        "starter_code": (
            "def isPalindromeNumber(x):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Maximum Subarray",
        "difficulty": "Medium",
        "topic": "Array",
        "description": (
            "Given an integer array nums, find the subarray with the largest sum, "
            "and return its sum."
        ),
        "example_input": "nums = [-2,1,-3,4,-1,2,1,-5,4]",
        "example_output": "6",
        "explanation": "The subarray [4,-1,2,1] has the largest sum 6.",
        "constraints": "1 <= nums.length <= 10^5",
        "function_name": "maxSubArray",
        "sample_input": "[-2,1,-3,4,-1,2,1,-5,4]",
        "sample_output": "6",
        "hidden_testcases": [
            [[-2, 1, -3, 4, -1, 2, 1, -5, 4], 6],
            [[1], 1],
            [[5, 4, -1, 7, 8], 23],
        ],
        "starter_code": (
            "def maxSubArray(nums):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Longest Substring Without Repeating Characters",
        "difficulty": "Medium",
        "topic": "String",
        "description": (
            "Given a string s, find the length of the longest substring "
            "without repeating characters."
        ),
        "example_input": 's = "abcabcbb"',
        "example_output": "3",
        "explanation": 'The answer is "abc", with length 3.',
        "constraints": "0 <= s.length <= 5 * 10^4",
        "function_name": "lengthOfLongestSubstring",
        "sample_input": '"abcabcbb"',
        "sample_output": "3",
        "hidden_testcases": [
            ["abcabcbb", 3],
            ["bbbbb", 1],
            ["pwwkew", 3],
        ],
        "starter_code": (
            "def lengthOfLongestSubstring(s):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Product of Array Except Self",
        "difficulty": "Medium",
        "topic": "Array",
        "description": (
            "Given an integer array nums, return an array answer such that "
            "answer[i] is equal to the product of all elements except nums[i]."
        ),
        "example_input": "nums = [1,2,3,4]",
        "example_output": "[24,12,8,6]",
        "explanation": "Each output element skips one index from the product.",
        "constraints": "2 <= nums.length <= 10^5",
        "function_name": "productExceptSelf",
        "sample_input": "[1,2,3,4]",
        "sample_output": "[24, 12, 8, 6]",
        "hidden_testcases": [
            [[1, 2, 3, 4], [24, 12, 8, 6]],
            [[-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]],
            [[2, 3], [3, 2]],
        ],
        "starter_code": (
            "def productExceptSelf(nums):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Group Anagrams",
        "difficulty": "Medium",
        "topic": "String",
        "description": (
            "Given an array of strings strs, group the anagrams together. "
            "Return the groups sorted alphabetically inside each group."
        ),
        "example_input": 'strs = ["eat","tea","tan","ate","nat","bat"]',
        "example_output": '[["bat"],["nat","tan"],["ate","eat","tea"]]',
        "explanation": "Anagrams are grouped together.",
        "constraints": "1 <= strs.length <= 10^4",
        "function_name": "groupAnagrams",
        "sample_input": '["eat","tea","tan","ate","nat","bat"]',
        "sample_output": '[["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]',
        "hidden_testcases": [
            [
                ["eat", "tea", "tan", "ate", "nat", "bat"],
                [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
            ],
            [[""], [[""]]],
            [["a"], [["a"]]],
        ],
        "starter_code": (
            "def groupAnagrams(strs):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Merge Intervals",
        "difficulty": "Medium",
        "topic": "Array",
        "description": (
            "Given an array of intervals where intervals[i] = [start, end], "
            "merge all overlapping intervals."
        ),
        "example_input": "intervals = [[1,3],[2,6],[8,10],[15,18]]",
        "example_output": "[[1,6],[8,10],[15,18]]",
        "explanation": "Intervals [1,3] and [2,6] overlap, merge into [1,6].",
        "constraints": "1 <= intervals.length <= 10^4",
        "function_name": "merge",
        "sample_input": "[[1,3],[2,6],[8,10],[15,18]]",
        "sample_output": "[[1, 6], [8, 10], [15, 18]]",
        "hidden_testcases": [
            [[[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]],
            [[[1, 4], [4, 5]], [[1, 5]]],
            [[[1, 4], [0, 4]], [[0, 4]]],
        ],
        "starter_code": (
            "def merge(intervals):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Container With Most Water",
        "difficulty": "Medium",
        "topic": "Array",
        "description": (
            "You are given an integer array height of length n. "
            "Find two lines that together with the x-axis form a container, "
            "such that the container contains the most water."
        ),
        "example_input": "height = [1,8,6,2,5,4,8,3,7]",
        "example_output": "49",
        "explanation": "The max area of water is 49.",
        "constraints": "n == height.length, 2 <= n <= 10^5",
        "function_name": "maxArea",
        "sample_input": "[1,8,6,2,5,4,8,3,7]",
        "sample_output": "49",
        "hidden_testcases": [
            [[1, 8, 6, 2, 5, 4, 8, 3, 7], 49],
            [[1, 1], 1],
            [[4, 3, 2, 1, 4], 16],
        ],
        "starter_code": (
            "def maxArea(height):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Number of Islands",
        "difficulty": "Medium",
        "topic": "Graph",
        "description": (
            "Given an m x n 2D binary grid grid which represents a map of "
            "'1's (land) and '0's (water), return the number of islands."
        ),
        "example_input": 'grid = [["1","1","0"],["0","1","0"],["1","0","1"]]',
        "example_output": "3",
        "explanation": "There are three separate islands in the grid.",
        "constraints": "m == grid.length, n == grid[i].length",
        "function_name": "numIslands",
        "sample_input": '[["1","1","0"],["0","1","0"],["1","0","1"]]',
        "sample_output": "3",
        "hidden_testcases": [
            [
                [["1", "1", "0"], ["0", "1", "0"], ["1", "0", "1"]],
                3,
            ],
            [[["1", "1", "1"], ["0", "1", "0"], ["1", "1", "1"]], 1],
            [[["0"]], 0],
        ],
        "starter_code": (
            "def numIslands(grid):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
    {
        "title": "Trapping Rain Water",
        "difficulty": "Hard",
        "topic": "Array",
        "description": (
            "Given n non-negative integers representing an elevation map "
            "where the width of each bar is 1, compute how much water "
            "it can trap after raining."
        ),
        "example_input": "height = [0,1,0,2,1,0,1,3,2,1,2,1]",
        "example_output": "6",
        "explanation": "The elevation map traps 6 units of rain water.",
        "constraints": "n == height.length, 1 <= n <= 2 * 10^4",
        "function_name": "trap",
        "sample_input": "[0,1,0,2,1,0,1,3,2,1,2,1]",
        "sample_output": "6",
        "hidden_testcases": [
            [[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6],
            [[4, 2, 0, 3, 2, 5], 9],
            [[1, 2, 1], 0],
        ],
        "starter_code": (
            "def trap(height):\n"
            "    # Write your code here\n"
            "    pass\n"
        ),
    },
]

TOPICS = sorted({problem["topic"] for problem in PROBLEMS})
DIFFICULTIES = ["Easy", "Medium", "Hard"]
