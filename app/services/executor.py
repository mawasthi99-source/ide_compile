import subprocess
import tempfile
import os
import json

class CodeExecutor:
    def __init__(self, language, code):
        self.language = language
        self.code = code
    
    def execute_python(self, test_input, function_name):
        """Execute Python code with test input"""
        try:
            # Create a temporary file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                # Detect problem type by checking if 'operations' key exists
                if 'operations' in test_input:
                    # Complex OOP problem with multiple operations
                    test_code = self._generate_oop_test(test_input)
                else:
                    # Simple function call problem
                    test_code = self._generate_simple_test(test_input, function_name)
                
                f.write(test_code)
                temp_file = f.name
            
            # Execute the code
            result = subprocess.run(
                ['python3', temp_file],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            # Clean up
            os.unlink(temp_file)
            
            if result.returncode != 0:
                return {"error": result.stderr or "Execution failed"}
            
            return json.loads(result.stdout.strip())
        
        except subprocess.TimeoutExpired:
            if 'temp_file' in locals():
                os.unlink(temp_file)
            return {"error": "Execution timeout"}
        except Exception as e:
            return {"error": str(e)}
    
    def _generate_simple_test(self, test_input, function_name):
        """Generate test code for simple function problems"""
        return f"""{self.code}

import json
test_input = {repr(test_input)}
try:
    result = {function_name}(**test_input)
    print(json.dumps({{"result": result, "error": None}}))
except Exception as e:
    print(json.dumps({{"result": None, "error": str(e)}}))
"""
    
    def _generate_oop_test(self, test_input):
        """Generate test code for OOP problems with multiple operations"""
        return f"""{self.code}

import json

def execute_operations(operations):
    '''Execute a sequence of operations and return the final result'''
    library = None
    books = []
    members = []
    result = None
    
    for op in operations:
        op_type = op['type']
        
        try:
            if op_type == 'create_library':
                library = Library(op['name'])
            elif op_type == 'create_book':
                book = Book(op['title'], op['author'], op['isbn'])
                books.append(book)
            elif op_type == 'create_member':
                member = Member(op['name'], op['member_id'])
                members.append(member)
            elif op_type == 'add_book':
                library.add_book(books[op['book_index']])
            elif op_type == 'register_member':
                library.register_member(members[op['member_index']])
            elif op_type == 'borrow_book':
                result = members[op['member_index']].borrow_book(books[op['book_index']])
            elif op_type == 'return_book':
                members[op['member_index']].return_book(books[op['book_index']])
            elif op_type == 'get_available_books':
                result = library.get_available_books()
            else:
                raise ValueError(f"Unknown operation type: {{op_type}}")
        except Exception as e:
            raise Exception(f"Error in operation {{op_type}}: {{str(e)}}")
    
    return result

test_input = {repr(test_input)}
try:
    result = execute_operations(**test_input)
    print(json.dumps({{"result": result, "error": None}}))
except Exception as e:
    import traceback
    print(json.dumps({{"result": None, "error": str(e) + "\\n" + traceback.format_exc()}}))
"""
    
    def execute_java(self, test_input, function_name):
        """Execute Java code with test input"""
        try:
            import shutil
            # Create temporary directory
            temp_dir = tempfile.mkdtemp()
            java_file = os.path.join(temp_dir, "Solution.java")
            
            # Write user's code to file
            with open(java_file, 'w') as f:
                f.write(self.code)
            
            # Compile Java code
            compile_result = subprocess.run(
                ['javac', java_file],
                capture_output=True,
                text=True,
                timeout=10,
                cwd=temp_dir
            )
            
            if compile_result.returncode != 0:
                shutil.rmtree(temp_dir)
                return {"error": f"Compilation error: {compile_result.stderr}"}
            
            # Create a test runner file
            test_runner = self._create_java_test_runner(function_name, test_input)
            test_runner_file = os.path.join(temp_dir, "TestRunner.java")
            
            with open(test_runner_file, 'w') as f:
                f.write(test_runner)
            
            # Compile test runner
            compile_test = subprocess.run(
                ['javac', '-cp', temp_dir, test_runner_file],
                capture_output=True,
                text=True,
                timeout=10,
                cwd=temp_dir
            )
            
            if compile_test.returncode != 0:
                shutil.rmtree(temp_dir)
                return {"error": f"Test compilation error: {compile_test.stderr}"}
            
            # Execute
            exec_result = subprocess.run(
                ['java', '-cp', temp_dir, 'TestRunner'],
                capture_output=True,
                text=True,
                timeout=5,
                cwd=temp_dir
            )
            
            # Clean up
            shutil.rmtree(temp_dir)
            
            if exec_result.returncode != 0:
                return {"error": exec_result.stderr or "Execution failed"}
            
            # Parse output
            output = exec_result.stdout.strip()
            return json.loads(output)
        
        except subprocess.TimeoutExpired:
            if 'temp_dir' in locals():
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
            return {"error": "Execution timeout"}
        except Exception as e:
            if 'temp_dir' in locals():
                import shutil
                shutil.rmtree(temp_dir, ignore_errors=True)
            return {"error": str(e)}
    
    def _create_java_test_runner(self, function_name, test_input):
        """Create Java test runner based on function name"""
        
        if function_name == "two_sum" or function_name == "twoSum":
            nums = test_input.get('nums', [])
            target = test_input.get('target', 0)
            nums_str = ','.join(map(str, nums))
            return f'''
import java.util.Arrays;

public class TestRunner {{
    public static void main(String[] args) {{
        try {{
            Solution solution = new Solution();
            int[] nums = {{{nums_str}}};
            int target = {target};
            int[] result = solution.twoSum(nums, target);
            
            System.out.println("{{\\"result\\": [" + result[0] + "," + result[1] + "], \\"error\\": null}}");
        }} catch (Exception e) {{
            System.out.println("{{\\"result\\": null, \\"error\\": \\"" + e.getMessage() + "\\"}}");
        }}
    }}
}}
'''
        
        elif function_name == "is_palindrome" or function_name == "isPalindrome":
            s = test_input.get('s', '')
            # Escape quotes in string
            s_escaped = s.replace('\\', '\\\\').replace('"', '\\"')
            return f'''
public class TestRunner {{
    public static void main(String[] args) {{
        try {{
            Solution solution = new Solution();
            String s = "{s_escaped}";
            boolean result = solution.isPalindrome(s);
            
            System.out.println("{{\\"result\\": " + result + ", \\"error\\": null}}");
        }} catch (Exception e) {{
            System.out.println("{{\\"result\\": null, \\"error\\": \\"" + e.getMessage() + "\\"}}");
        }}
    }}
}}
'''
        else:
            return '''
public class TestRunner {
    public static void main(String[] args) {
        System.out.println("{\\"result\\": null, \\"error\\": \\"Function not supported\\"}");
    }
}
'''
    
    def run_test(self, test_case, function_name):
        """Run a single test case"""
        if self.language == "python":
            result = self.execute_python(test_case["input"], function_name)
        elif self.language == "java":
            result = self.execute_java(test_case["input"], function_name)
        else:
            return {"passed": False, "error": "Unsupported language"}
        
        if result.get("error"):
            return {"passed": False, "error": result["error"]}
        
        passed = result["result"] == test_case["expected"]
        return {
            "passed": passed,
            "expected": test_case["expected"],
            "actual": result["result"]
        }