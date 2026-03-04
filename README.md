# AI Resume Analyzer

A production-ready FastAPI backend to upload resume PDFs, extract text, and analyze the contents using AI.

## Project Structure
- `src/` - Application source code and APIs.
- `tests/` - Unit tests.
- `src/config.py` - Configuration loading and validation.

## Setup Instructions
1. Install requirements:
   `pip install -r requirements.txt`
2. Create `.env` file and add your OpenAI API Key:
   `OPENAI_API_KEY=your_key_here`
3. Run the development server:
   `uvicorn src.main:app --reload`

## Usage Examples

Upload a PDF file to the `/analyze` endpoint:
```bash
curl -X 'POST' \
  'http://localhost:8000/analyze' \
  -H 'accept: application/json' \
  -H 'Content-Type: multipart/form-data' \
  -F 'file=@resume.pdf'
```
