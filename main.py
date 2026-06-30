import asyncio
import csv
from google.antigravity import Agent, LocalAgentConfig

async def main():
    # 1. Read customer reviews from CSV
    reviews = []
    try:
        with open('customer_reviews.csv', mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                reviews.append(f"Review ID: {row['Review_ID']}\nFeedback: {row['Customer_Review']}\n")
    except FileNotFoundError:
        print("Error: customer_reviews.csv not found.")
        return

    reviews_text = "\n---\n".join(reviews)

    # 2. Build the prompt for the Antigravity Agent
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

    # 3. Configure and run the Antigravity Agent
    config = LocalAgentConfig()
    async with Agent(config) as agent:
        response = await agent.chat(prompt)
        report = await response.text()
        print(report)

if __name__ == "__main__":
    asyncio.run(main())
