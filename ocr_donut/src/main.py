from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.controller.ocr_controller import router as ocr_router
from src.controller.classifier_controller import router as classifier_router  # thêm
from src.controller.translate_controller import router as translate_router
import os

# Khởi tạo FastAPI app
app = FastAPI(
    title="OCR Service API",
    description="Nhận diện văn bản từ hình ảnh sử dụng EasyOCR + phân loại + tóm tắt",
    version="1.0.0"
)

# Đăng ký router cho API
app.include_router(ocr_router, prefix="/ocr", tags=["OCR"])
app.include_router(classifier_router, prefix="/classify", tags=["Classifier"])
app.include_router(translate_router, prefix="/translate", tags=["Translate"])

# Mount thư mục chứa file HTML tĩnh
app.mount("/static", StaticFiles(directory="src/static"), name="static")

# Trả về file HTML khi người dùng truy cập /ui
@app.get("/ui")
def serve_ui():
    return FileResponse(os.path.join("src", "static", "index.html"))

# Route cho trang dịch
@app.get("/translate-ui")
def serve_translate_ui():
    return FileResponse(os.path.join("src", "static", "translate.html"))

# Route mặc định
@app.get("/")
def root():
    return {"message": "Welcome to the OCR API! Go to /docs for API or /ui for UI."}

# Chạy app bằng uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="127.0.0.1", port=8001, reload=True)