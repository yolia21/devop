import os
import csv
import asyncio
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from google.antigravity import Agent, LocalAgentConfig

app = FastAPI()

# HTML page template (white-labeled)
HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise Operations Analyzer</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0b0f19;
            --card-bg: rgba(17, 24, 39, 0.7);
            --primary: #2563eb;
            --primary-hover: #1d4ed8;
            --text-color: #f3f4f6;
            --text-muted: #9ca3af;
            --border: rgba(255, 255, 255, 0.08);
            --shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        }
        
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            background-image: radial-gradient(circle at 10% 20%, rgba(37, 99, 235, 0.1) 0%, transparent 40%),
                              radial-gradient(circle at 90% 80%, rgba(37, 99, 235, 0.05) 0%, transparent 40%);
        }
        
        .container {
            width: 100%;
            max-width: 800px;
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 40px;
            box-shadow: var(--shadow);
            transition: all 0.3s ease;
        }
        
        header {
            text-align: center;
            margin-bottom: 30px;
        }
        
        h1 {
            font-size: 2.2rem;
            font-weight: 800;
            letter-spacing: -0.5px;
            background: linear-gradient(135deg, #60a5fa 0%, #2563eb 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }
        
        p.subtitle {
            font-size: 1rem;
            color: var(--text-muted);
            font-weight: 400;
        }
        
        .action-area {
            display: flex;
            justify-content: center;
            margin-bottom: 30px;
        }
        
        button {
            background: linear-gradient(135deg, var(--primary) 0%, #1d4ed8 100%);
            color: white;
            border: none;
            padding: 14px 32px;
            font-size: 1rem;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.3);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.45);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        button:disabled {
            background: #374151;
            color: #9ca3af;
            cursor: not-allowed;
            box-shadow: none;
            transform: none;
        }
        
        .spinner {
            display: none;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 0.8s ease-in-out infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .output-area {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        
        label {
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        textarea {
            width: 100%;
            height: 350px;
            background: rgba(0, 0, 0, 0.2);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 16px;
            color: var(--text-color);
            font-family: 'Inter', monospace;
            font-size: 0.95rem;
            line-height: 1.6;
            resize: none;
            outline: none;
            transition: border-color 0.3s ease;
        }
        
        textarea:focus {
            border-color: var(--primary);
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Enterprise Operations Analyzer</h1>
            <p class="subtitle">Proprietary business intelligence engine for real-time customer data diagnostics</p>
        </header>
        
        <div class="action-area">
            <button id="runBtn" onclick="runDiagnostics()">
                <div class="spinner" id="spinner"></div>
                <span id="btnText">Run Diagnostics</span>
            </button>
        </div>
        
        <div class="output-area">
            <label for="report">Diagnostic Report Output</label>
            <textarea id="report" readonly placeholder="Waiting for diagnostics run..."></textarea>
        </div>
    </div>
    
    <script>
        async function runDiagnostics() {
            const btn = document.getElementById('runBtn');
            const spinner = document.getElementById('spinner');
            const btnText = document.getElementById('btnText');
            const reportArea = document.getElementById('report');
            
            btn.disabled = true;
            spinner.style.display = 'block';
            btnText.textContent = 'Processing...';
            reportArea.value = 'Contacting analyzer server and processing dataset...';
            
            try {
                const response = await fetch('/api/analyze');
                if (!response.ok) {
                    throw new Error(`Server returned status: ${response.status}`);
                }
                const data = await response.json();
                reportArea.value = data.report || 'No report returned.';
            } catch (err) {
                reportArea.value = `Error running diagnostics: ${err.message}`;
            } finally {
                btn.disabled = false;
                spinner.style.display = 'none';
                btnText.textContent = 'Run Diagnostics';
            }
        }
    </script>
</body>
</html>"""

@app.get("/", response_class=HTMLResponse)
def read_root():
    return HTML_CONTENT

@app.get("/api/analyze")
async def analyze_data():
    # 1. Read customer reviews from CSV
    reviews = []
    csv_filename = 'customer_reviews.csv'
    
    # Try finding customer_reviews.csv in the current dir or parent dir (Vercel serverless environment path resolution)
    if not os.path.exists(csv_filename):
        csv_filename = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'customer_reviews.csv')
        
    try:
        with open(csv_filename, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                reviews.append(f"Review ID: {row['Review_ID']}\nFeedback: {row['Customer_Review']}\n")
    except FileNotFoundError:
        return {"report": f"Error: customer_reviews.csv not found at {csv_filename}."}

    reviews_text = "\n---\n".join(reviews)

    # 2. Build the prompt for the Operations Agent
    prompt = f"""
You are an automated Business Intelligence and Operations Agent. Your purpose is to analyze raw customer feedback data, categorize operational issues, and generate actionable insights for the executive management team.

Here is the customer feedback data:
{reviews_text}

Instructions:
1. Categorization: Read each piece of feedback and assign it to one of the following core business categories: [Shipping & Logistics, Product Quality, Customer Service, Website/App Experience, Pricing].
2. Sentiment Analysis: Classify the tone of each review as Positive, Neutral, or Negative.
3. Bottleneck Identification: Flag any specific recurring issues (e.g., "delayed shipping to the East Coast," "broken zippers," "website cart crashing").
4. Actionable Insights: Based on the data, generate 2-3 strategic recommendations for management to improve operations and increase customer retention.

Output Format:
Return the final analysis strictly in the following structured format:

[Executive Summary]
A 2-sentence overview of the current customer sentiment and main operational challenges.

[Categorized Data Breakdown]
Category Name: (Number of tickets) - (Primary issue identified)

[Critical Operational Bottlenecks]
Detail the most urgent issues costing the business money or reputation.

[Strategic Recommendations]
(Recommendation 1)
(Recommendation 2)
"""

    # 3. Configure and run the Agent
    config = LocalAgentConfig()
    async with Agent(config) as agent:
        response = await agent.chat(prompt)
        report = await response.text()
        return {"report": report}
