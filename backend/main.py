import json

import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, UploadFile

from backend.segmentation import FEATURES, segment_customers
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CustomerIQ API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["POST"],
    allow_headers=["*"],
)


@app.post("/api/segment")
def segment(file: UploadFile):
    try:
        customers = pd.read_csv(file.file, dtype={"CustomerID": "string"})
    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError):
        raise HTTPException(status_code=400, detail="Upload a readable CSV file.")

    required_columns = ["CustomerID", *FEATURES]
    missing = [column for column in required_columns if column not in customers]
    if missing:
        raise HTTPException(
            status_code=400, detail=f"Missing columns: {', '.join(missing)}"
        )

    features = customers[FEATURES].apply(pd.to_numeric, errors="coerce")
    if not np.isfinite(features.to_numpy(dtype=float)).all():
        raise HTTPException(
            status_code=400,
            detail="Annual income and spending score must contain valid numbers.",
        )

    if len(features.drop_duplicates()) < 5:
        raise HTTPException(
            status_code=400,
            detail="Provide at least five distinct income and spending score pairs.",
        )

    customers[FEATURES] = features
    results = segment_customers(customers)

    summary = results.groupby("Cluster", as_index=False).agg(
        customer_count=("CustomerID", "size"),
        average_income=(FEATURES[0], "mean"),
        average_spending_score=(FEATURES[1], "mean"),
    )

    return {
        "total_customers": len(results),
        "segments": summary.round(2).to_dict(orient="records"),
        "customers": json.loads(
            results[["CustomerID", *FEATURES, "Cluster"]].to_json(orient="records")
        ),
    }