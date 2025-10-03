from fastapi import APIRouter, UploadFile, File, Depends
from app.services.ocr.engine import ocr_engine
from app.services.nlp.regex_parser import extract_with_regex
from app.services.nlp.ner_biobert import extract_with_biobert
from app.services.nlp.simplifier import simplify_lab_results
from app.api.deps import get_current_active_user

router = APIRouter(prefix="/reports", tags=["reports"])

@router.post("/upload")
async def upload_report(
    file: UploadFile = File(...),
    current_user = Depends(get_current_active_user)
):
    raw_text = ocr_engine(file)
    # You can later store this in DB (Report model)
    return {"raw_text": raw_text}

@router.post("/analyze")
async def analyze_report(
    file: UploadFile = File(...),
    current_user = Depends(get_current_active_user)
):
    raw_text = ocr_engine(file)

    # Step 1: Extract using regex
    lab_values_regex = extract_with_regex(raw_text)

    # Step 2: Extract using BioBERT (merge with regex)
    lab_values_ner = extract_with_biobert(raw_text)
    lab_values = {**lab_values_ner, **lab_values_regex}  # regex overrides NER if duplicates

    # Step 3: Simplify / interpret
    interpretations = simplify_lab_results(lab_values)

    return {
        "raw_text": raw_text,
        "lab_values": lab_values,
        "interpretations": interpretations
    }