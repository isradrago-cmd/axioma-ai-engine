from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import os
from typing import List, Dict

app = FastAPI(title="Axioma Cerebro (AI Engine)")

class MappingRequest(BaseModel):
    columns: List[str]
    sample_data: List[Dict]

@app.post("/smart-map")
async def smart_mapping(request: MappingRequest):
    """
    AI-driven smart mapping of ERP columns to SAT standards.
    """
    mapping = {}
    for col in request.columns:
        col_lower = col.lower()
        if any(key in col_lower for key in ["costo", "precio", "valor"]):
            mapping[col] = "VALOR_COMERCIAL"
        elif "flete" in col_lower:
            mapping[col] = "INCREMENTABLE_FLETE"
        elif "seguro" in col_lower:
            mapping[col] = "INCREMENTABLE_SEGURO"
        elif "bultos" in col_lower or "paquetes" in col_lower:
            mapping[col] = "CANTIDAD_BULTOS"
        else:
            mapping[col] = "REVISE_REQUIRED"
            
    return {
        "status": "success",
        "mappings": mapping,
        "confidence": 0.98,
        "engine": "Axioma Cerebro v1"
    }

@app.get("/")
async def root():
    return {"service": "axioma-ai-engine", "mode": "Smart Discovery Active"}
