#ocr_controller
from fastapi import APIRouter, UploadFile, File
from src.service.ocr_service import OCRService
from src.utils.file_helper import save_temp_file
from src.model.result import OCRResult
from pydantic import BaseModel  # <--- thêm dòng này
import os

router = APIRouter()
ocr_service = OCRService()

@router.post("/read", response_model=OCRResult)
async def read_text(file: UploadFile = File(...)):
    file_path = save_temp_file(file)
    try:
        text = ocr_service.read_text(file_path)
    finally:
        try:
            os.remove(file_path)
        except:
            pass
    return OCRResult(filename=file.filename, text=text)

# -----------------------
# Summarizer endpoint
# -----------------------
class TextIn(BaseModel):   # <--- khai báo TextIn đây
    text: str

@router.post("/summarize")
def summarize_text(payload: TextIn):
    text = payload.text or ""
    if not text.strip():
        return {"summary": ""}
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if len(lines) >= 3:
        summary = "\n".join(lines[:3])
    else:
        summary = text[:300] + ("..." if len(text) > 300 else "")
    return {"summary": summary}
