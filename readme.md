# 🔍 AI Multi-Agent Research Assistant

An AI-powered research platform that automates web research, content extraction, report generation, quality evaluation, and PDF export using multiple AI agents.

---

## 🚀 Live Demo

🔗 [Streamlit App](https://multi-agent-ai-research-aarushi.streamlit.app/)

---

## 📂 GitHub Repository

🔗 [GitHub Repository](https://github.com/Aarushi2803/Multi-Agent-AI-Research)

---

# 📌 Problem

Researching a topic manually often requires:

- Searching across multiple websites
- Reading lengthy articles and blogs
- Comparing information from different sources
- Organizing findings
- Writing structured reports

This process is time-consuming, repetitive, and prone to missing important insights.

---

# 💡 Solution

Built an AI Multi-Agent Research Assistant that automates the complete research workflow.

The system:

1. Searches the web for relevant and recent information
2. Extracts content from trusted online sources
3. Generates a structured research report
4. Reviews report quality using a Critic Agent
5. Creates downloadable PDF reports
6. Provides users with a simple Streamlit-based interface

---

# ✅ Results

- Automated the end-to-end research pipeline
- Reduced manual effort required for topic research
- Generated structured reports with source references
- Added AI-powered quality review and feedback
- Enabled one-click PDF export for research reports
- Delivered an interactive web application using Streamlit

---

# 🏗️ System Architecture

```text
User Input
    |
    v
Search Agent
    |
    v
Tavily Search
    |
    v
Web Scraping
    |
    v
Writer Agent
    |
    v
Critic Agent
    |
    v
PDF Generator
    |
    v
Streamlit Dashboard
```

---

# ✨ Features

## 🔍 Web Search

- Searches the web using Tavily Search API
- Retrieves recent and relevant information
- Collects multiple research sources

## 🌐 Content Extraction

- Extracts webpage content using BeautifulSoup
- Removes unwanted HTML elements
- Cleans extracted text for downstream processing

## 📝 AI Report Generation

Creates structured reports containing:

- Introduction
- Key Findings
- Conclusion
- References

## 🎯 AI Critic Agent

Reviews generated reports and provides:

- Quality Score
- Strengths
- Areas of Improvement
- Final Verdict

## 📄 PDF Export

- Converts reports into downloadable PDF format
- Includes research report and critic review
- Enables easy sharing and documentation

## 🎨 Interactive Streamlit UI

- Research topic input
- Research status tracking
- Search results viewer
- Scraped content viewer
- Report display
- Critic review section
- PDF download functionality

---

# 🛠️ Tech Stack

### AI & LLM

- Groq
- GPT-OSS-20B
- LangChain

### Search Engine

- Tavily Search API

### Web Scraping

- BeautifulSoup
- Requests

### Frontend

- Streamlit

### PDF Generation

- ReportLab

### Backend

- Python

---

# 📂 Project Structure

```text
AI-Multi-Agent-Research-Assistant/
│
├── app.py
├── pipeline.py
├── agents.py
├── tools.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Aarushi2803/Multi-Agent-AI-Research
cd project-name
```

## 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

## 3️⃣ Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

# ▶️ Run Locally

```bash
streamlit run app.py
```

---

# 📸 Screenshots

## Home Page

![Project Screenshot](home.png)![alt text](home.png)


## PDF Export

📄 [View PDF Report](ipl_research_report.pdf)

---

# 🚧 Challenges Faced

### Tool Calling Issues

- Encountered tool-calling JSON parsing issues while integrating LLM agents.

### PDF Generation Errors

- AI-generated HTML-like text caused ReportLab parsing failures.
- Implemented robust PDF handling to support AI-generated outputs.

### Streamlit Session Management

- Report content disappeared after page refresh and downloads.
- Solved using Streamlit Session State.

### Web Content Extraction

- Cleaned and processed noisy webpage content for improved report generation.

---

# 📚 Key Learnings

- Multi-Agent Design Patterns
- LangChain Agent Workflows
- Tool Usage and Orchestration
- Prompt Engineering
- Web Scraping
- Streamlit Development
- PDF Generation
- AI Report Evaluation

---

# 🔮 Future Improvements

- Research History
- Citation Tracking
- Follow-up Question Support
- RAG Integration
- Vector Database Support
- Multi-document Research
- Source Reliability Scoring
- Export to DOCX
- Research Report Templates

---

# 📈 Resume Highlights

### Problem

Manual research requires searching multiple websites, validating sources, and compiling structured findings.

### Solution

Built a Multi-Agent AI Research Assistant that automates search, extraction, report generation, evaluation, and PDF export using LangChain, Groq, Tavily Search, and Streamlit.

### Results

Created an end-to-end AI-powered research workflow capable of generating structured reports, automated quality reviews, and downloadable PDF outputs from real-time web data.

---

# 👩‍💻 Author

**Aarushi Mandloi**

- IIT Madras BS Degree in Data Science and Applications
- Aspiring AI  LLM Applications, and Generative AI

---

## ⭐ If you found this project useful, consider starring the repository.