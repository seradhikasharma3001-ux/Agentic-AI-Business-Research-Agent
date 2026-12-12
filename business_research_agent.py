# PROJECT: AGENTIC AI BUSINESS RESEARCH AGENT
### **Project Objective – Agentic AI Business Research Agent**
#The objective of this project is to develop an AI-powered Business Research Agent using Agentic AI that can independently plan research tasks, collect relevant information, analyse findings, make decisions, and generate structured business research reports with actionable insights and recommendations.
#**Main Goals:**
# Automate multi-step business research tasks.
# Break complex research questions into smaller tasks.
# Collect and analyse relevant information.
# Enable AI-driven decision-making.
# Generate business insights and recommendations.
# Prepare structured research reports with minimal manual effort.
# SECTION 1: PROJECT SETUP & IMPORT LIBRARIES
# Objective:
# To prepare the Python environment and import required libraries.
#import library
import os
from dotenv import load_dotenv
from google import genai

# Loading environment variables
load_dotenv()

print("Project Setup Completed Successfully!")
print("Required Libraries Imported Successfully!")
# SECTION 2: AI AGENT CONFIGURATION
# Objective:
# To connect Gemini API and configure the AI agent.

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API Key not found!")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"

print("AI Agent Configured Successfully!")
# SECTION 3: USER RESEARCH INPUT
# Objective:
# To accept a business topic from the user.
research_topic = input("\nEnter your business research topic: ")

if not research_topic.strip():
    raise ValueError("Research topic cannot be empty!")

print("\nResearch Topic:", research_topic)
print("Research Input Received Successfully!")

# SECTION 4: TASK PLANNING
# Objective:
# To break the research task into smaller steps.

prompt = f"""
You are an AI business research planner.

Research Topic: {research_topic}

Create a step-by-step research plan with 5 tasks.
Keep the tasks clear and practical.
"""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt
)

research_plan = response.text

print("\nRESEARCH PLAN:")
print(research_plan)
# SECTION 5: INFORMATION RESEARCH
# Objective:
# To collect relevant information using research tools.
# SECTION 5: INFORMATION RESEARCH

# Objective:
# To collect relevant information about the business research topic.

research_prompt = f"""
You are a business research analyst.

Research Topic: {research_topic}

Prepare research findings covering:
1. Market overview
2. Industry trends
3. Major competitors
4. Growth opportunities
5. Business challenges

Use your available knowledge.
Do not invent statistics or sources.
Clearly mention when information needs verification.
"""

research_response = client.models.generate_content(
    model=MODEL,
    contents=research_prompt
)

research_findings = research_response.text

print("\nINFORMATION RESEARCH:")
print(research_findings)
# SECTION 6: INFORMATION ANALYSIS
# Objective:
# To analyse collected information and identify findings.
analysis_prompt = f"""
You are a professional business analyst.

Research Topic: {research_topic}

Research Findings:
{research_findings}

Analyse the information and explain:
1. Key findings
2. Market trends
3. Growth opportunities
4. Business challenges
5. Important observations

Provide a structured analysis in simple professional English.
"""

analysis_response = client.models.generate_content(
    model=MODEL,
    contents=analysis_prompt
)

analysis_result = analysis_response.text

print("\nINFORMATION ANALYSIS:")
print(analysis_result)

# SECTION 7: DECISION MAKING
# Objective:
# To determine the next appropriate research action.

decision_prompt = f"""
You are an AI business decision-making agent.

Research Topic: {research_topic}

Research Analysis:
{analysis_result}

Evaluate the analysis and decide:

1. Are the research findings sufficient?
2. What are the major business opportunities?
3. What are the major risks?
4. What action should a business take next?

Provide a clear decision with reasons and recommendations.
"""

decision_response = client.models.generate_content(
    model=MODEL,
    contents=decision_prompt
)

decision_result = decision_response.text

print("\nDECISION MAKING:")
print(decision_result)
# SECTION 8: BUSINESS INSIGHTS
# Objective:
# To generate meaningful business insights and recommendations.

insights_prompt = f"""
You are a senior business consultant.

Research Topic: {research_topic}

Research Findings:
{research_findings}

Analysis:
{analysis_result}

Decision:
{decision_result}

Generate business insights covering:
1. Key business opportunities
2. Target customers
3. Competitive advantages
4. Business growth strategies
5. Practical recommendations

Provide clear and actionable insights.
"""

insights_response = client.models.generate_content(
    model=MODEL,
    contents=insights_prompt
)

business_insights = insights_response.text

print("\nBUSINESS INSIGHTS:")
print(business_insights)
# SECTION 9: REPORT GENERATION
# Objective:
# To create a structured business research report.
final_report = f"""
BUSINESS RESEARCH REPORT
================================

Research Topic:
{research_topic}

1. RESEARCH PLAN
{research_plan}

2. INFORMATION RESEARCH
{research_findings}

3. INFORMATION ANALYSIS
{analysis_result}

4. DECISION MAKING
{decision_result}

5. BUSINESS INSIGHTS
{business_insights}

================================
END OF REPORT
"""

with open("business_research_report.txt", "w", encoding="utf-8") as file:
    file.write(final_report)

print("\nBusiness Research Report Generated Successfully!")
print("Report saved as business_research_report.txt")

# SECTION 10: FINAL OUTPUT & TESTING
# Objective:
# To test the complete agent workflow and display the final report.
with open("business_research_report.txt", "r", encoding="utf-8") as file:
    report = file.read()

print("\n" + "=" * 50)
print("FINAL BUSINESS RESEARCH REPORT")
print("=" * 50)

print(report)

print("\nAgent Workflow Completed Successfully!")