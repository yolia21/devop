import os
import asyncio
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from google.antigravity import Agent, LocalAgentConfig

app = FastAPI()

# Pydantic model for request body validation
class FeedbackRequest(BaseModel):
    feedback_text: str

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
            padding: 40px 20px;
            background-image: radial-gradient(circle at 10% 20%, rgba(37, 99, 235, 0.1) 0%, transparent 40%),
                              radial-gradient(circle at 90% 80%, rgba(37, 99, 235, 0.05) 0%, transparent 40%);
        }
        
        .container {
            width: 100%;
            max-width: 850px;
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 40px;
            box-shadow: var(--shadow);
            display: flex;
            flex-direction: column;
            gap: 24px;
        }
        
        header {
            text-align: center;
        }
        
        h1 {
            font-size: 2.2rem;
            font-weight: 800;
            letter-spacing: -0.5px;
            background: linear-gradient(135deg, #60a5fa 0%, #2563eb 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
        }
        
        p.subtitle {
            font-size: 1rem;
            color: var(--text-muted);
            font-weight: 400;
        }
        
        .input-group, .output-group {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }
        
        label {
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.75px;
        }
        
        textarea {
            width: 100%;
            background: rgba(0, 0, 0, 0.25);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 16px;
            color: var(--text-color);
            font-family: 'Inter', monospace;
            font-size: 0.95rem;
            line-height: 1.6;
            resize: vertical;
            outline: none;
            transition: all 0.3s ease;
        }
        
        textarea:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.2);
        }
        
        #feedbackInput {
            height: 180px;
        }
        
        #reportOutput {
            height: 320px;
        }
        
        .action-area {
            display: flex;
            justify-content: center;
        }
        
        button {
            background: linear-gradient(135deg, var(--primary) 0%, #1d4ed8 100%);
            color: white;
            border: none;
            padding: 14px 40px;
            font-size: 1rem;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.3);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            display: flex;
            align-items: center;
            gap: 12px;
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
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Enterprise Operations Analyzer</h1>
            <p class="subtitle">Proprietary business intelligence engine for real-time customer data diagnostics</p>
        </header>
        
        <div class="input-group">
            <label for="feedbackInput">Input Raw Customer Feedback Data</label>
            <textarea id="feedbackInput" placeholder="Enter customer reviews or tickets here (e.g. ID, Review text)...">Review_ID,Customer_Review
101,The new shirt I bought is great, but it took three weeks to arrive. The shipping to the East Coast is way too slow.
102,I love the design of the jacket, but the zipper broke after wearing it twice. Not great quality.
103,Customer service was incredibly helpful when I needed to process a return. Great experience!
104,Every time I try to add an item to my cart on the mobile app, it crashes. I gave up and bought it somewhere else.
105,The prices are getting a little too high for basic t-shirts. I might start shopping elsewhere.
106,My package arrived damaged. The box was crushed and the item inside was bent.
107,I had a question about sizing and the live chat agent ignored me for 20 minutes before disconnecting. 
108,The shoes fit perfectly! However, the tracking link never updated so I didn't know when they were coming.</textarea>
        </div>
        
        <div class="action-area">
            <button id="runBtn" onclick="runDiagnostics()">
                <div class="spinner" id="spinner"></div>
                <span id="btnText">Run Diagnostics</span>
            </button>
        </div>
        
        <div class="output-group">
            <label for="reportOutput">Diagnostic Report Output</label>
            <textarea id="reportOutput" readonly placeholder="Waiting for diagnostics run..."></textarea>
        </div>
    </div>
    
    <script>
        async function runDiagnostics() {
            const btn = document.getElementById('runBtn');
            const spinner = document.getElementById('spinner');
            const btnText = document.getElementById('btnText');
            const reportArea = document.getElementById('reportOutput');
            const feedbackInput = document.getElementById('feedbackInput');
            
            const rawText = feedbackInput.value.trim();
            if (!rawText) {
                alert('Please input some customer feedback data before running diagnostics.');
                return;
            }
            
            btn.disabled = true;
            spinner.style.display = 'block';
            btnText.textContent = 'Processing...';
            reportArea.value = 'Contacting analyzer server and processing dataset...';
            
            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ feedback_text: rawText })
                });
                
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

@app.post("/api/analyze")
async def analyze_data(request: FeedbackRequest):
    # 1. Inject the feedback_text received from the frontend directly into the Operations Agent's prompt
    prompt = f"""
You are an automated Business Intelligence and Operations Agent. Your purpose is to analyze raw customer feedback data, categorize operational issues, and generate actionable insights for the executive management team.

Here is the customer feedback data input by the user:
{request.feedback_text}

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

    # 2. Configure and run the Agent
    config = LocalAgentConfig()
    async with Agent(config) as agent:
        response = await agent.chat(prompt)
        report = await response.text()
        return {"report": report}
