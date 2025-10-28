from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db, Submission

router = APIRouter()

@router.get("/submissions/{user_id}/details")
async def get_user_submissions_with_code(user_id: str, db: Session = Depends(get_db)):
    """Get all submissions for a user with full code"""
    submissions = db.query(Submission).filter(
        Submission.user_id == user_id
    ).order_by(Submission.created_at.desc()).all()
    
    return {
        "submissions": [
            {
                "id": s.id,
                "problem_id": s.problem_id,
                "language": s.language,
                "code": s.code,  # Full code included
                "test_passed": s.test_passed,
                "test_total": s.test_total,
                "score_percentage": s.score_percentage,
                "status": s.status,
                "created_at": s.created_at.isoformat()
            }
            for s in submissions
        ]
    }

@router.get("/submissions/{user_id}")
async def get_user_submissions(user_id: str, db: Session = Depends(get_db)):
    """Get all submissions for a user"""
    submissions = db.query(Submission).filter(
        Submission.user_id == user_id
    ).order_by(Submission.created_at.desc()).all()
    
    return {
        "submissions": [
            {
                "id": s.id,
                "problem_id": s.problem_id,
                "language": s.language,
                "test_passed": s.test_passed,
                "test_total": s.test_total,
                "score_percentage": s.score_percentage,
                "status": s.status,
                "created_at": s.created_at.isoformat()
            }
            for s in submissions
        ]
    }

@router.get("/submission/{submission_id}")
async def get_submission(submission_id: int, db: Session = Depends(get_db)):
    """Get specific submission details"""
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    
    return {
        "id": submission.id,
        "user_id": submission.user_id,
        "problem_id": submission.problem_id,
        "language": submission.language,
        "code": submission.code,
        "test_passed": submission.test_passed,
        "test_total": submission.test_total,
        "score_percentage": submission.score_percentage,
        "status": submission.status,
        "created_at": submission.created_at.isoformat()
    }
