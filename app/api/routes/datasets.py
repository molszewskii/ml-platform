import pandas as pd
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.dataset_service import analyze_dataset

router = APIRouter(
    prefix="/datasets",
    tags=["Datasets"]
)

@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    if not (file.filename or "").lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )
    try:
        content = await file.read()
        if not content:
            raise HTTPException(
                status_code=400,
                detail="Empty content"
            )
        analysis = analyze_dataset(content)
        return{
            "filename": file.filename,
            "analysis": analysis
        }
    except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError):
        raise HTTPException(
            status_code=400,
            detail="Invalid file"
        )