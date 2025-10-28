# FastAPI Coding Platform

A lightweight coding practice platform similar to LeetCode, built with FastAPI, SQLite, and vanilla JavaScript.

## Features

- User authentication with User ID
- 2 coding problems with 3 visible test cases each
- Support for Python and Java
- Run code against visible test cases
- Submit code to run against all test cases (including hidden ones)
- SQLite database to store submissions and scores
- Clean, responsive IDE interface

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Run the setup script:**
   ```bash
   python3 setup.py
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

4. **Access the application:**
   Open your browser and navigate to:
   ```
   http://localhost:8000
   ```

## Usage

1. **Enter User ID**: On the home page, enter any user ID (e.g., "user123")
2. **Select Problem**: Choose a problem from the sidebar
3. **Select Language**: Choose Python or Java from the dropdown
4. **Write Code**: Write your solution in the code editor
5. **Run Code**: Click "Run Code" to test against visible test cases
6. **Submit**: Click "Submit" to test against all test cases and save your submission

## Project Structure

```
.
├── app/
│   ├── main.py                 # FastAPI application
│   ├── models/
│   │   └── database.py         # SQLAlchemy models
│   ├── routers/
│   │   ├── ide.py              # IDE endpoints
│   │   └── submissions.py      # Submission endpoints
│   ├── services/
│   │   └── executor.py         # Code execution service
│   ├── problems/
│   │   └── problems.py         # Problem definitions
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       ├── main.js
│   │       └── ide.js
│   └── templates/
│       ├── index.html
│       └── ide.html
├── requirements.txt
└── coding_platform.db          # SQLite database (created on first run)
```

## API Endpoints

- `GET /` - Home page
- `GET /ide/{user_id}` - IDE page
- `GET /api/problems` - Get all problems
- `GET /api/problems/{problem_id}` - Get specific problem
- `POST /api/run` - Run code against visible test cases
- `POST /api/submit` - Submit code and run against all test cases
- `GET /api/submissions/{user_id}` - Get user submissions
- `GET /api/submission/{submission_id}` - Get specific submission

## Database Schema

### Submissions Table
- id (Primary Key)
- user_id (String)
- problem_id (Integer)
- language (String)
- code (Text)
- test_passed (Integer)
- test_total (Integer)
- score_percentage (Float)
- status (String: "passed" or "failed")
- created_at (DateTime)

## Notes

- **Java Support**: Java code execution requires JDK to be installed on the system
- **Security**: This is a development version. For production, add proper authentication, sandboxing, and security measures
- **Code Execution**: Code runs in temporary files with timeout protection

## Troubleshooting

1. **Port already in use**: Change the port in the uvicorn command:
   ```bash
   uvicorn app.main:app --reload --port 8001
   ```

2. **Java not found**: Install JDK:
   - Ubuntu/Debian: `sudo apt-get install default-jdk`
   - macOS: `brew install openjdk`
   - Windows: Download from Oracle or OpenJDK

3. **Database errors**: Delete `coding_platform.db` and restart the application

## Future Enhancements

- Add more problems
- Implement proper user authentication
- Add leaderboard
- Support more programming languages
- Add code syntax highlighting
- Implement real-time collaboration
- Add problem difficulty levels
