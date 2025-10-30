from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.models.database import get_db, Submission
from app.problems.problems import PROBLEMS
from app.services.executor import CodeExecutor

router = APIRouter()

class RunCodeRequest(BaseModel):
    user_id: str
    problem_id: int
    language: str
    code: str

class SubmitCodeRequest(BaseModel):
    user_id: str
    problem_id: int
    language: str
    code: str

@router.get("/problems")
async def get_problems():
    """Get all available problems"""
    return {
        "problems": [
            {
                "id": p["id"],
                "title": p["title"],
                "description": p["description"]
            }
            for p in PROBLEMS.values()
        ]
    }

@router.get("/problems/{problem_id}")
async def get_problem(problem_id: int):
    """Get specific problem with template"""
    if problem_id not in PROBLEMS:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    problem = PROBLEMS[problem_id]
    return {
        "id": problem["id"],
        "title": problem["title"],
        "description": problem["description"],
        "python_template": problem["python_template"],
        "java_template": problem["java_template"],
        "c_template": problem.get("c_template", "// Not available for this problem"),
        "cpp_template": problem.get("cpp_template", "// Not available for this problem"),
        "test_cases": [
            {"input": tc["input"], "expected": tc["expected"]}
            for tc in problem["test_cases"]
        ]
    }

@router.get("/check-submission/{user_id}/{problem_id}")
async def check_submission(user_id: str, problem_id: int, db: Session = Depends(get_db)):
    """Check if user has already submitted this problem"""
    submission = db.query(Submission).filter(
        Submission.user_id == user_id,
        Submission.problem_id == problem_id
    ).first()
    
    if submission:
        return {
            "submitted": True,
            "submission_id": submission.id,
            "score_percentage": submission.score_percentage,
            "status": submission.status,
            "created_at": submission.created_at.isoformat()
        }
    
    return {"submitted": False}

@router.post("/run")
async def run_code(request: RunCodeRequest):
    """Run code against visible test cases"""
    if request.problem_id not in PROBLEMS:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    problem = PROBLEMS[request.problem_id]
    executor = CodeExecutor(request.language, request.code)
    
    results = []
    passed_count = 0
    
    for i, test_case in enumerate(problem["test_cases"]):
        result = executor.run_test(test_case, problem["function_name"])
        results.append({
            "test_number": i + 1,
            "passed": result.get("passed", False),
            "expected": result.get("expected"),
            "actual": result.get("actual"),
            "error": result.get("error")
        })
        if result.get("passed"):
            passed_count += 1
    
    return {
        "results": results,
        "passed": passed_count,
        "total": len(problem["test_cases"]),
        "percentage": (passed_count / len(problem["test_cases"])) * 100
    }

@router.post("/submit")
async def submit_code(request: SubmitCodeRequest, db: Session = Depends(get_db)):
    """Submit code and run against all test cases (including hidden)"""
    if request.problem_id not in PROBLEMS:
        raise HTTPException(status_code=404, detail="Problem not found")
    
    # Check if user has already submitted this problem
    existing_submission = db.query(Submission).filter(
        Submission.user_id == request.user_id,
        Submission.problem_id == request.problem_id
    ).first()
    
    if existing_submission:
        raise HTTPException(
            status_code=400, 
            detail=f"You have already submitted this problem. Submission ID: {existing_submission.id}"
        )
    
    problem = PROBLEMS[request.problem_id]
    executor = CodeExecutor(request.language, request.code)
    
    # Combine visible and hidden test cases
    all_test_cases = problem["test_cases"] + problem["hidden_test_cases"]
    
    results = []
    passed_count = 0
    
    for i, test_case in enumerate(all_test_cases):
        result = executor.run_test(test_case, problem["function_name"])
        results.append({
            "test_number": i + 1,
            "passed": result.get("passed", False),
            "hidden": i >= len(problem["test_cases"])
        })
        if result.get("passed"):
            passed_count += 1
    
    total_tests = len(all_test_cases)
    score_percentage = (passed_count / total_tests) * 100
    status = "passed" if passed_count == total_tests else "failed"
    
    # Save submission to database
    submission = Submission(
        user_id=request.user_id,
        problem_id=request.problem_id,
        language=request.language,
        code=request.code,
        test_passed=passed_count,
        test_total=total_tests,
        score_percentage=score_percentage,
        status=status
    )
    
    db.add(submission)
    db.commit()
    db.refresh(submission)
    
    return {
        "submission_id": submission.id,
        "results": results,
        "passed": passed_count,
        "total": total_tests,
        "percentage": score_percentage,
        "status": status
    }