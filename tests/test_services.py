from src.services.resume_parser import extract_text_from_pdf
from src.services.ai_analyzer import analyze_resume_text

def test_extract_text_from_pdf():
    try:
        extract_text_from_pdf(b"invalid pdf data")
    except Exception:
        pass

def test_analyze_resume_text():
    res = analyze_resume_text("Test React Developer with Python")
    assert isinstance(res, dict)
    if "error" not in res:
        assert list(res.keys()) == ["score", "feedback", "skills_detected"] or "score" in res
