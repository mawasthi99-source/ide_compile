# Problem definitions with test cases

PROBLEMS = {
    1: {
        "id": 1,
        "title": "Two Sum",
        "description": "Given an array of integers nums and an integer target, return indices of the two numbers that add up to target.\n\nYou may assume that each input would have exactly one solution.\n\nExample:\nInput: nums = [2,7,11,15], target = 9\nOutput: [0,1]\nExplanation: nums[0] + nums[1] == 9, so return [0, 1].",
        "function_name": "two_sum",
        "python_template": '''def two_sum(nums, target):
    # Write your code here
    pass
''',
        "java_template": '''public class Solution {
    public int[] twoSum(int[] nums, int target) {
        // Write your code here
        return new int[]{};
    }
}
''',
        "test_cases": [
            {"input": {"nums": [2, 7, 11, 15], "target": 9}, "expected": [0, 1]},
            {"input": {"nums": [3, 2, 4], "target": 6}, "expected": [1, 2]},
            {"input": {"nums": [3, 3], "target": 6}, "expected": [0, 1]},
        ],
        "hidden_test_cases": [
            {"input": {"nums": [1, 5, 8, 12], "target": 13}, "expected": [0, 3]},
            {"input": {"nums": [-1, -2, -3, -4, -5], "target": -8}, "expected": [2, 4]},
            {"input": {"nums": [0, 4, 3, 0], "target": 0}, "expected": [0, 3]},
        ]
    },
    2: {
        "id": 2,
        "title": "Palindrome Check",
        "description": "Given a string s, return true if it is a palindrome, false otherwise.\n\nA palindrome is a string that reads the same forward and backward.\n\nExample:\nInput: s = \"racecar\"\nOutput: true\n\nInput: s = \"hello\"\nOutput: false",
        "function_name": "is_palindrome",
        "python_template": '''def is_palindrome(s):
    # Write your code here
    pass
''',
        "java_template": '''public class Solution {
    public boolean isPalindrome(String s) {
        // Write your code here
        return false;
    }
}
''',
        "test_cases": [
            {"input": {"s": "racecar"}, "expected": True},
            {"input": {"s": "hello"}, "expected": False},
            {"input": {"s": "a"}, "expected": True},
        ],
        "hidden_test_cases": [
            {"input": {"s": "madam"}, "expected": True},
            {"input": {"s": "python"}, "expected": False},
            {"input": {"s": ""}, "expected": True},
        ]
    }
}
