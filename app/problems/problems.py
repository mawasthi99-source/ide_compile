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
        "c_template": '''#include <stdio.h>
#include <stdlib.h>

// Return an array of size 2 with the indices
// Note: The returned array must be malloced
int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    // Write your code here
    *returnSize = 2;
    int* result = (int*)malloc(2 * sizeof(int));
    return result;
}
''',
        "cpp_template": '''#include <vector>
using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        // Write your code here
        return {};
    }
};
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
        "c_template": '''#include <stdio.h>
#include <string.h>
#include <stdbool.h>

// Return true if string is palindrome, false otherwise
bool isPalindrome(char* s) {
    // Write your code here
    return false;
}
''',
        "cpp_template": '''#include <string>
using namespace std;

class Solution {
public:
    bool isPalindrome(string s) {
        // Write your code here
        return false;
    }
};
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
    },
    3: {
        "id": 3,
        "title": "Library Management System",
        "description": "Create a simple library management system with multiple classes.\n\nImplement the following classes:\n\n1. **Book** class with:\n   - Constructor: __init__(title, author, isbn)\n   - Attributes: title, author, isbn, is_available (default True)\n   - Method: borrow() - marks book as unavailable, returns True if successful, False if already borrowed\n   - Method: return_book() - marks book as available\n\n2. **Member** class with:\n   - Constructor: __init__(name, member_id)\n   - Attributes: name, member_id, borrowed_books (list)\n   - Method: borrow_book(book) - adds book to borrowed_books if available, returns True/False\n   - Method: return_book(book) - removes book from borrowed_books\n\n3. **Library** class with:\n   - Constructor: __init__(name)\n   - Attributes: name, books (list), members (list)\n   - Method: add_book(book) - adds book to library\n   - Method: register_member(member) - adds member to library\n   - Method: get_available_books() - returns count of available books\n\nNote: This problem is only available in Python and Java.",
        "function_name": "test_library_system",
        "python_template": '''class Book:
    def __init__(self, title, author, isbn):
        # Write your code here
        pass
    
    def borrow(self):
        # Write your code here
        pass
    
    def return_book(self):
        # Write your code here
        pass

class Member:
    def __init__(self, name, member_id):
        # Write your code here
        pass
    
    def borrow_book(self, book):
        # Write your code here
        pass
    
    def return_book(self, book):
        # Write your code here
        pass

class Library:
    def __init__(self, name):
        # Write your code here
        pass
    
    def add_book(self, book):
        # Write your code here
        pass
    
    def register_member(self, member):
        # Write your code here
        pass
    
    def get_available_books(self):
        # Write your code here
        pass
''',
        "java_template": '''public class Book {
    private String title;
    private String author;
    private String isbn;
    private boolean isAvailable;
    
    public Book(String title, String author, String isbn) {
        // Write your code here
    }
    
    public boolean borrow() {
        // Write your code here
        return false;
    }
    
    public void returnBook() {
        // Write your code here
    }
    
    public boolean isAvailable() {
        return isAvailable;
    }
}

class Member {
    private String name;
    private String memberId;
    private java.util.List<Book> borrowedBooks;
    
    public Member(String name, String memberId) {
        // Write your code here
    }
    
    public boolean borrowBook(Book book) {
        // Write your code here
        return false;
    }
    
    public void returnBook(Book book) {
        // Write your code here
    }
    
    public int getBorrowedBooksCount() {
        return borrowedBooks.size();
    }
}

class Library {
    private String name;
    private java.util.List<Book> books;
    private java.util.List<Member> members;
    
    public Library(String name) {
        // Write your code here
    }
    
    public void addBook(Book book) {
        // Write your code here
    }
    
    public void registerMember(Member member) {
        // Write your code here
    }
    
    public int getAvailableBooks() {
        // Write your code here
        return 0;
    }
}

public class Solution {
    // This is just a wrapper class for the submission system
}
''',
        "c_template": "// This problem is not available in C",
        "cpp_template": "// This problem is not available in C++",
        "test_cases": [
            {
                "input": {
                    "operations": [
                        {"type": "create_library", "name": "City Library"},
                        {"type": "create_book", "title": "Python 101", "author": "John", "isbn": "123"},
                        {"type": "create_member", "name": "Alice", "member_id": "M001"},
                        {"type": "add_book", "book_index": 0},
                        {"type": "register_member", "member_index": 0},
                        {"type": "get_available_books"}
                    ]
                },
                "expected": 1
            },
            {
                "input": {
                    "operations": [
                        {"type": "create_library", "name": "Tech Library"},
                        {"type": "create_book", "title": "Java Basics", "author": "Jane", "isbn": "456"},
                        {"type": "create_member", "name": "Bob", "member_id": "M002"},
                        {"type": "add_book", "book_index": 0},
                        {"type": "register_member", "member_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 0},
                        {"type": "get_available_books"}
                    ]
                },
                "expected": 0
            },
            {
                "input": {
                    "operations": [
                        {"type": "create_library", "name": "School Library"},
                        {"type": "create_book", "title": "Math", "author": "Smith", "isbn": "789"},
                        {"type": "create_book", "title": "Science", "author": "Jones", "isbn": "101"},
                        {"type": "create_member", "name": "Charlie", "member_id": "M003"},
                        {"type": "add_book", "book_index": 0},
                        {"type": "add_book", "book_index": 1},
                        {"type": "register_member", "member_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 0},
                        {"type": "get_available_books"}
                    ]
                },
                "expected": 1
            }
        ],
        "hidden_test_cases": [
            {
                "input": {
                    "operations": [
                        {"type": "create_library", "name": "Public Library"},
                        {"type": "create_book", "title": "History", "author": "Brown", "isbn": "111"},
                        {"type": "create_member", "name": "David", "member_id": "M004"},
                        {"type": "add_book", "book_index": 0},
                        {"type": "register_member", "member_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 0},
                        {"type": "return_book", "member_index": 0, "book_index": 0},
                        {"type": "get_available_books"}
                    ]
                },
                "expected": 1
            },
            {
                "input": {
                    "operations": [
                        {"type": "create_library", "name": "University Library"},
                        {"type": "create_book", "title": "Physics", "author": "Einstein", "isbn": "222"},
                        {"type": "create_book", "title": "Chemistry", "author": "Curie", "isbn": "333"},
                        {"type": "create_book", "title": "Biology", "author": "Darwin", "isbn": "444"},
                        {"type": "create_member", "name": "Eve", "member_id": "M005"},
                        {"type": "add_book", "book_index": 0},
                        {"type": "add_book", "book_index": 1},
                        {"type": "add_book", "book_index": 2},
                        {"type": "register_member", "member_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 1},
                        {"type": "get_available_books"}
                    ]
                },
                "expected": 1
            },
            {
                "input": {
                    "operations": [
                        {"type": "create_library", "name": "Community Library"},
                        {"type": "create_book", "title": "Art", "author": "Picasso", "isbn": "555"},
                        {"type": "create_member", "name": "Frank", "member_id": "M006"},
                        {"type": "add_book", "book_index": 0},
                        {"type": "register_member", "member_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 0},
                        {"type": "borrow_book", "member_index": 0, "book_index": 0},
                        {"type": "get_available_books"}
                    ]
                },
                "expected": 0
            }
        ]
    }
}