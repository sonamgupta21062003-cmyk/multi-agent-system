#  Multi-Agent AI Research Assistant

An AI-powered research application that automates web research through a sequential workflow of search, webpage extraction, report generation, and AI-based critique.

##  Tech Stack & Skills

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)![Google Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)![Tavily](https://img.shields.io/badge/Tavily_Search-00A67E?style=for-the-badge)![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4B8BBE?style=for-the-badge)![Requests](https://img.shields.io/badge/Requests-2CA5E0?style=for-the-badge)![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge)


**Core Concepts:** Multi-Agent AI Systems · LLM Integration · Tool Calling · Prompt Engineering · Web Scraping · Workflow Orchestration · API Integration · AI Application Deployment
##  Live Demo

<img width="1902" height="511" alt="image" src="https://github.com/user-attachments/assets/dd0a5bc9-d1ef-47f3-8071-247c6c107d71" />


##  Project Overview

The Multi-Agent AI Research Assistant accepts a research topic and processes it through four stages:

1. **Web Search:** Retrieves relevant web results using Tavily.
2. **Source Extraction:** Selects a relevant URL and extracts webpage content using Requests and BeautifulSoup.
3. **Report Generation:** Uses Google Gemini 2.5 Flash to create a structured research report.
4. **Report Critique:** Evaluates the generated report and provides a score, strengths, improvement areas, and a final verdict.

The application is built using Python, LangChain, Google Gemini, Tavily, and Streamlit.

##  Business Problem

Researching a topic manually often requires searching multiple websites, reading lengthy webpages, organizing information, and evaluating the quality of the final report.

This application demonstrates how an AI-assisted workflow can bring these activities together into one interface, helping users generate an initial research report and receive a separate critique.

##  System Architecture

```mermaid
flowchart TD
    A[User enters research topic] --> B[Streamlit Application]
    B --> C[Search Agent]
    C --> D[Tavily Web Search]
    D --> E[Search Results]
    E --> F[Reader Agent]
    F --> G[BeautifulSoup Web Scraper]
    G --> H[Extracted Web Content]
    H --> I[Research Writer]
    E --> I
    I --> J[Gemini Research Report]
    J --> K[Research Critic]
    K --> L[Critique and Score]
    J --> M[Final Streamlit Output]
    L --> M
```

## ⚙️ Technology Stack

- **Programming:** Python
- **LLM:** Google Gemini 2.5 Flash
- **Agent Framework:** LangChain
- **Search API:** Tavily
- **Web Scraping:** Requests, BeautifulSoup
- **Output Parsing:** LangChain StrOutputParser
- **Frontend:** Streamlit
- **Configuration:** Python dotenv and Streamlit Secrets

## Workflow Explanation

### 1. Web Search Agent

The search agent uses the Tavily tool to find relevant information about the user's topic. It returns up to five results containing titles, URLs, and snippets.

### 2. Research Reader Agent

The reader receives the search results, selects one relevant URL, and invokes the webpage scraping tool to extract readable content.

### 3. Research Writer

The writer combines search snippets and extracted webpage content. Gemini generates a structured report containing:

- Introduction
- Key Findings
- Conclusion
- Sources

### 4. Research Critic

The critic independently evaluates the generated report and returns:

- Overall score
- Strengths
- Areas to improve
- One-line verdict

The critique is displayed separately; it does not automatically rewrite the report.

##  Project Structure

```text
multi-agent-system/
│
├── app.py
├── agents.py
├── tools.py
├── pipeline.py
├── requirements.txt
├── .gitignore
└── mltai1.mp4
```

##  Codebase Walkthrough

| File | Responsibility |
|---|---|
| `app.py` | Streamlit interface, user input, execution, and result display |
| `agents.py` | Gemini initialization, search and reader agents, writer and critic chains |
| `tools.py` | Tavily search and webpage scraping tools |
| `pipeline.py` | Sequential orchestration of all four workflow stages |
| `requirements.txt` | Python project dependencies |
| `.gitignore` | Excludes environment files, caches, and IDE configuration |

##  Application Interface

<!-- Add a committed screenshot of the application interface here. -->

The interface allows users to submit a research topic and view search results, extracted content, the generated report, and critic feedback.

## Environment Configuration

Create a local `.env` file for local development:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
Tavily_API_KEY=your_tavily_api_key
```

For Streamlit Cloud, configure these keys under the application's Secrets settings instead of committing them to the repository.

##  Run Locally

Clone the repository:

```bash
git clone https://github.com/sonamgupta21062003-cmyk/multi-agent-system.git
cd multi-agent-system
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your API keys, then launch:

```bash
streamlit run app.py
```

##  Current Scope and Limitations

- The reader currently selects one URL from the search results.
- Extracted webpage content is limited to 3,000 characters.
- Webpage access and content extraction depend on the target website.
- The critic provides feedback but does not automatically revise the report.
- Generated findings should be checked against the original sources before being relied upon.

##  Skills Demonstrated

Python | LangChain | LLM Integration | Google Gemini | AI Agents | Tool Calling | Prompt Engineering | Tavily API | Web Scraping | Streamlit | API Integration | Workflow Orchestration | AI Application Deployment

## 👩‍💻 Author

**Sonam Gupta**

[GitHub](https://github.com/sonamgupta21062003-cmyk) | [LinkedIn](https://www.linkedin.com/in/sonam-gupta-a5a9b6402/)
