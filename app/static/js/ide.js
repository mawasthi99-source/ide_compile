let currentProblem = null;
let currentUserId = null;

// Initialize
document.addEventListener('DOMContentLoaded', async () => {
    const pathParts = window.location.pathname.split('/');
    currentUserId = pathParts[pathParts.length - 1];
    document.getElementById('userIdDisplay').textContent = currentUserId;
    
    await loadProblems();
});

async function loadProblems() {
    try {
        const response = await fetch('/api/problems');
        const data = await response.json();
        
        const problemsList = document.getElementById('problemsList');
        problemsList.innerHTML = '';
        
        data.problems.forEach((problem, index) => {
            const div = document.createElement('div');
            div.className = 'problem-item';
            div.innerHTML = `<strong>${problem.id}. ${problem.title}</strong>`;
            div.onclick = () => loadProblem(problem.id);
            problemsList.appendChild(div);
            
            if (index === 0) {
                loadProblem(problem.id);
            }
        });
    } catch (error) {
        console.error('Error loading problems:', error);
    }
}

async function loadProblem(problemId) {
    try {
        const response = await fetch(`/api/problems/${problemId}`);
        currentProblem = await response.json();
        
        document.getElementById('problemTitle').textContent = currentProblem.title;
        document.getElementById('problemDescription').innerHTML = 
            `<p>${currentProblem.description.replace(/\\n/g, '<br>')}</p>`;
        
        // Check if already submitted
        const checkResponse = await fetch(`/api/check-submission/${currentUserId}/${problemId}`);
        const checkData = await checkResponse.json();
        
        if (checkData.submitted) {
            // Show submission status
            const submissionDiv = document.createElement('div');
            submissionDiv.style.cssText = 'background: #fff3cd; border: 2px solid #ffc107; padding: 15px; border-radius: 8px; margin: 15px 0;';
            submissionDiv.innerHTML = `
                <h4 style="margin: 0 0 10px 0; color: #856404;">⚠️ Already Submitted</h4>
                <p style="margin: 5px 0;"><strong>Submission ID:</strong> ${checkData.submission_id}</p>
                <p style="margin: 5px 0;"><strong>Score:</strong> ${checkData.score_percentage.toFixed(1)}%</p>
                <p style="margin: 5px 0;"><strong>Status:</strong> ${checkData.status.toUpperCase()}</p>
                <p style="margin: 5px 0;"><strong>Submitted At:</strong> ${new Date(checkData.created_at).toLocaleString()}</p>
                <p style="margin: 10px 0 0 0; color: #856404;"><em>You cannot submit this problem again.</em></p>
            `;
            document.getElementById('problemDescription').appendChild(submissionDiv);
            
            // Disable submit button
            const submitBtn = document.querySelector('.btn-submit');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.style.opacity = '0.5';
                submitBtn.style.cursor = 'not-allowed';
                submitBtn.title = 'Already submitted';
            }
        } else {
            // Enable submit button
            const submitBtn = document.querySelector('.btn-submit');
            if (submitBtn) {
                submitBtn.disabled = false;
                submitBtn.style.opacity = '1';
                submitBtn.style.cursor = 'pointer';
                submitBtn.title = '';
            }
        }
        
        // Display test cases
        const testCasesDiv = document.getElementById('testCases');
        testCasesDiv.innerHTML = '<h3>Test Cases:</h3>';
        currentProblem.test_cases.forEach((tc, i) => {
            const div = document.createElement('div');
            div.className = 'test-case';
            div.innerHTML = `
                <strong>Test Case ${i + 1}:</strong><br>
                Input: ${JSON.stringify(tc.input)}<br>
                Expected: ${JSON.stringify(tc.expected)}
            `;
            testCasesDiv.appendChild(div);
        });
        
        // Set template code based on selected language
        updateCodeTemplate();
        
        // Mark active problem
        document.querySelectorAll('.problem-item').forEach(item => {
            item.classList.remove('active');
            if (item.textContent.startsWith(`${problemId}.`)) {
                item.classList.add('active');
            }
        });
        
        document.getElementById('output').innerHTML = '';
    } catch (error) {
        console.error('Error loading problem:', error);
    }
}

function updateCodeTemplate() {
    if (!currentProblem) return;
    
    const language = document.getElementById('languageSelect').value;
    let template = '';
    
    switch(language) {
        case 'python':
            template = currentProblem.python_template;
            break;
        case 'java':
            template = currentProblem.java_template;
            break;
        case 'c':
            template = currentProblem.c_template || '// Not available for this problem';
            break;
        case 'cpp':
            template = currentProblem.cpp_template || '// Not available for this problem';
            break;
    }
    
    document.getElementById('codeEditor').value = template;
}

document.getElementById('languageSelect')?.addEventListener('change', updateCodeTemplate);

async function runCode() {
    const code = document.getElementById('codeEditor').value;
    const language = document.getElementById('languageSelect').value;
    
    if (!code.trim()) {
        alert('Please write some code first');
        return;
    }
    
    // Check if code is just a template/placeholder
    if (code.includes('// Not available for this problem') || 
        code.includes('// This problem is not available')) {
        alert('This problem is not available in the selected language. Please choose a different language.');
        return;
    }
    
    document.getElementById('output').innerHTML = '<p>Running tests...</p>';
    
    try {
        const response = await fetch('/api/run', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                user_id: currentUserId,
                problem_id: currentProblem.id,
                language: language,
                code: code
            })
        });
        
        const result = await response.json();
        displayRunResults(result);
    } catch (error) {
        document.getElementById('output').innerHTML = 
            `<p style="color: red;">Error: ${error.message}</p>`;
    }
}

function displayRunResults(result) {
    const output = document.getElementById('output');
    output.innerHTML = `<h3>Results: ${result.passed}/${result.total} tests passed (${result.percentage.toFixed(1)}%)</h3>`;
    
    result.results.forEach(test => {
        const div = document.createElement('div');
        div.className = test.passed ? 'test-result test-passed' : 'test-result test-failed';
        
        let html = `<strong>Test ${test.test_number}: ${test.passed ? '✓ PASSED' : '✗ FAILED'}</strong><br>`;
        if (!test.passed) {
            if (test.error) {
                html += `Error: ${test.error}`;
            } else {
                html += `Expected: ${JSON.stringify(test.expected)}<br>`;
                html += `Got: ${JSON.stringify(test.actual)}`;
            }
        }
        div.innerHTML = html;
        output.appendChild(div);
    });
}

async function submitCode() {
    const code = document.getElementById('codeEditor').value;
    const language = document.getElementById('languageSelect').value;
    
    if (!code.trim()) {
        alert('Please write some code first');
        return;
    }
    
    // Check if code is just a template/placeholder
    if (code.includes('// Not available for this problem') || 
        code.includes('// This problem is not available')) {
        alert('This problem is not available in the selected language. Please choose a different language.');
        return;
    }
    
    if (!confirm('Are you sure you want to submit? You can only submit ONCE per problem. This will run against all test cases including hidden ones.')) {
        return;
    }
    
    document.getElementById('output').innerHTML = '<p>Submitting and running all tests...</p>';
    
    try {
        const response = await fetch('/api/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                user_id: currentUserId,
                problem_id: currentProblem.id,
                language: language,
                code: code
            })
        });
        
        if (!response.ok) {
            const error = await response.json();
            alert(`Submission failed: ${error.detail}`);
            document.getElementById('output').innerHTML = 
                `<p style="color: red;">Error: ${error.detail}</p>`;
            return;
        }
        
        const result = await response.json();
        displaySubmitResults(result);
        
        // Disable submit button after successful submission
        const submitBtn = document.querySelector('.btn-submit');
        submitBtn.disabled = true;
        submitBtn.style.opacity = '0.5';
        submitBtn.style.cursor = 'not-allowed';
        submitBtn.title = 'Already submitted';
        
    } catch (error) {
        document.getElementById('output').innerHTML = 
            `<p style="color: red;">Error: ${error.message}</p>`;
    }
}

function displaySubmitResults(result) {
    const output = document.getElementById('output');
    const statusColor = result.status === 'passed' ? '#28a745' : '#dc3545';
    
    output.innerHTML = `
        <h3 style="color: ${statusColor}">
            Submission ${result.status.toUpperCase()}!
        </h3>
        <p><strong>Score: ${result.passed}/${result.total} tests passed (${result.percentage.toFixed(1)}%)</strong></p>
        <p>Submission ID: ${result.submission_id}</p>
    `;
    
    result.results.forEach(test => {
        const div = document.createElement('div');
        div.className = test.passed ? 'test-result test-passed' : 'test-result test-failed';
        div.innerHTML = `
            <strong>Test ${test.test_number} ${test.hidden ? '(Hidden)' : ''}: 
            ${test.passed ? '✓ PASSED' : '✗ FAILED'}</strong>
        `;
        output.appendChild(div);
    });
}
