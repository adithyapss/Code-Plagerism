from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from core.ast_handler import ASTHandler
from core.comparator import Comparator
import time

app = FastAPI(title="CodeClone API")

# Enable CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ComparisonRequest(BaseModel):
    code1: str
    code2: str
    threshold: float = 0.70

class Evidence(BaseModel):
    type: str
    description: str
    nodes: int

class ComparisonResponse(BaseModel):
    similarity: float
    percentage: str
    flagged: bool
    ast_sim: float
    token_sim: float
    stats1: dict
    stats2: dict
    scan_time: float
    evidence: list[Evidence]

class FileData(BaseModel):
    filename: str
    content: str

class BatchComparisonRequest(BaseModel):
    files: list[FileData]
    threshold: float = 0.70

class BatchResult(BaseModel):
    file1: str
    file2: str
    similarity: float
    percentage: str
    flagged: bool
    ast_sim: float
    token_sim: float
    evidence: list[Evidence]

class BatchAnalysis(BaseModel):
    high_risk_files: list[str]
    risk_level: str
    summary_note: str

class BatchResponse(BaseModel):
    results: list[BatchResult]
    total_pairs: int
    flagged_pairs: int
    scan_time: float
    analysis: BatchAnalysis

handler = ASTHandler()
comparator = Comparator()

@app.post("/analyze", response_model=ComparisonResponse)
async def analyze_code(request: ComparisonRequest):
    # ... (existing analyze_code remains the same)
    start_time = time.time()
    struct1 = handler.get_ast_structure(request.code1)
    struct2 = handler.get_ast_structure(request.code2)
    tokens1 = handler.get_tokens(request.code1)
    tokens2 = handler.get_tokens(request.code2)
    
    if not struct1 or not struct2:
        raise HTTPException(status_code=400, detail="Could not parse code. Ensure it is valid Python.")
    
    comparator.threshold = request.threshold
    result = comparator.compare_code(struct1, struct2, tokens1, tokens2)
    
    stats1 = handler.get_stats(request.code1)
    stats2 = handler.get_stats(request.code2)
    
    return {
        "similarity": result['similarity'],
        "ast_sim": result['ast_sim'],
        "token_sim": result['token_sim'],
        "percentage": result['percentage'],
        "flagged": result['flagged'],
        "stats1": stats1,
        "stats2": stats2,
        "scan_time": round(time.time() - start_time, 3),
        "evidence": result['evidence']
    }

@app.post("/analyze-batch", response_model=BatchResponse)
async def analyze_batch(request: BatchComparisonRequest):
    start_time = time.time()
    results = []
    flagged_pairs = 0
    file_risk_counter = {}
    
    # Pre-parse all files
    parsed_files = []
    for f in request.files:
        struct = handler.get_ast_structure(f.content)
        tokens = handler.get_tokens(f.content)
        if struct:
            parsed_files.append({"name": f.filename, "struct": struct, "tokens": tokens})
            file_risk_counter[f.filename] = 0
    
    if len(parsed_files) < 2:
        raise HTTPException(status_code=400, detail="Need at least two valid Python files for batch analysis.")
    
    comparator.threshold = request.threshold
    
    # Pairwise comparison
    for i in range(len(parsed_files)):
        for j in range(i + 1, len(parsed_files)):
            f1 = parsed_files[i]
            f2 = parsed_files[j]
            res = comparator.compare_code(f1['struct'], f2['struct'], f1['tokens'], f2['tokens'])
            
            if res['flagged']:
                flagged_pairs += 1
                file_risk_counter[f1['name']] += 1
                file_risk_counter[f2['name']] += 1
                
            results.append({
                "file1": f1['name'],
                "file2": f2['name'],
                "similarity": res['similarity'],
                "ast_sim": res['ast_sim'],
                "token_sim": res['token_sim'],
                "percentage": res['percentage'],
                "flagged": res['flagged'],
                "evidence": res['evidence']
            })
            
    # Batch Analysis Logic
    high_risk_files = [name for name, count in file_risk_counter.items() if count > 0]
    high_risk_files.sort(key=lambda x: file_risk_counter[x], reverse=True)
    
    risk_level = "Low"
    if flagged_pairs > (len(results) * 0.5): risk_level = "Critical"
    elif flagged_pairs > (len(results) * 0.2): risk_level = "High"
    elif flagged_pairs > 0: risk_level = "Moderate"
    
    summary_note = f"Found {flagged_pairs} suspicious pairs across {len(parsed_files)} files. "
    if risk_level == "Critical":
        summary_note += "Widespread similarity detected. Potential leak or group collaboration."
    elif risk_level == "High":
        summary_note += "Significant plagiarism clusters identified."
    elif risk_level == "Moderate":
        summary_note += "Isolated cases of similarity found."
    else:
        summary_note += "No significant plagiarism detected."

    # Sort results by similarity (highest first)
    results.sort(key=lambda x: x['similarity'], reverse=True)
    
    return {
        "results": results,
        "total_pairs": len(results),
        "flagged_pairs": flagged_pairs,
        "scan_time": round(time.time() - start_time, 3),
        "analysis": {
            "high_risk_files": high_risk_files[:5],
            "risk_level": risk_level,
            "summary_note": summary_note
        }
    }

@app.get("/")
async def read_index():
    return FileResponse('codeplager.html')

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
