# CustomerIQ

CustomerIQ is a web app that uses K-Means to group customers by annual income and spending score. Upload a CSV to see how customers are grouped in an interactive scatter plot and a segment summary table.

## Features

- Upload and validate customer data from a CSV.
- Group customers into five segments using K-Means.
- Explore the segments in a color-coded scatter plot.
- Compare segment sizes, average annual income, and average spending scores.

## Technology stack

 Frontend - Next.js, React, TypeScript, Tailwind CSS, Recharts 

 
 Backend  - Python, FastAPI, Uvicorn 
 
 Data processing and clustering  - pandas, NumPy, scikit-learn 

## Project structure

 `backend/main.py` - FastAPI app and CSV upload endpoint 
 
 `backend/segmentation.py` - Feature scaling and K-Means clustering 
 
 `frontend/app/page.tsx` - CustomerIQ dashboard 
 
 `frontend/app/CustomerScatterPlot.tsx` - Interactive scatter plot 
 
 `notebook/` - Original Jupyter notebook 

## Run locally on Windows

Install Python and Node.js with npm. Then open two PowerShell terminals in the project root.

### 1. Start the backend

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn python-multipart pandas numpy scikit-learn
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --port 8001
```

FastAPI's interactive documentation is available at http://127.0.0.1:8001/docs.

### 2. Start the frontend

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open http://localhost:3000 in your browser. Keep both terminals running while using the app.

## Use the dashboard

1. Choose a CSV file.
2. Click **Analyze customers**.
3. Review the scatter plot and segment summary.

The CSV must contain these column names:

```csv
CustomerID,Annual Income (k$),Spending Score (1-100)
```

Use numeric values for annual income and spending score, and include at least five distinct income and spending score pairs. CustomerIQ uses `CustomerID` to identify records and uses the other two columns for clustering.

The original sample dataset produced **200 customers across five segments**. The dataset is kept locally and excluded from this repository, so use your own CSV with the required columns.
