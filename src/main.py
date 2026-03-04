from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import RedirectResponse
from src.services.resume_parser import extract_text_from_pdf
from src.services.ai_analyzer import analyze_resume_text

app = FastAPI(title="AI Resume Analyzer")

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

@app.post("/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    contents = await file.read()
    try:
        text = extract_text_from_pdf(contents)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse PDF: {str(e)}")
        
    analysis = analyze_resume_text(text)
    
    return {
        "filename": file.filename,
        "analysis": analysis
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}
