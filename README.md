# 🌌 ORBIT — Autonomous Research Intelligence

### An AI-powered multi-agent research assistant that searches the web, extracts relevant information, generates structured research reports, and evaluates their quality — all through an interactive Streamlit interface.

\<p align="center">
&#x20; \<strong>🤖 Agentic AI \&nbsp;·\&nbsp; 🔎 Autonomous Research \&nbsp;·\&nbsp; 🧠 Intelligent Analysis \&nbsp;·\&nbsp; 📝 Report Generation\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.11+-blue?logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/LangChain-Agentic_AI-green?logo=chainlink](https://img.shields.io/badge/LangChain-Agentic_AI-green?logo=chainlink)" />
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-Interactive_UI-red?logo=streamlit](https://img.shields.io/badge/Streamlit-Interactive_UI-red?logo=streamlit)" />
&#x20; \<img src="[https://img.shields.io/badge/LLM-GPT--4o--mini-purple](https://img.shields.io/badge/LLM-GPT--4o--mini-purple)" />
&#x20; \<img src="[https://img.shields.io/badge/Search-Tavily-orange](https://img.shields.io/badge/Search-Tavily-orange)" />
&#x20; \<img src="[https://img.shields.io/badge/License-MIT-yellow](https://img.shields.io/badge/License-MIT-yellow)" />
\</p>

---

## 🚀 What is ORBIT?

**ORBIT (Autonomous Research Intelligence)** is a multi-agent AI research system built using Python, LangChain, and Streamlit.

Traditional research often involves manually searching multiple websites, reading lengthy articles, organizing findings, and writing reports.

ORBIT aims to automate this entire workflow through a coordinated team of specialized AI agents.

Rather than depending on a single LLM response, ORBIT divides research into distinct stages:

- **Search:** Discover relevant information from the web.
- **Read:** Extract useful content from selected web pages.
- **Write:** Synthesize findings into a structured research report.
- **Critique:** Evaluate the generated report and provide quality feedback.

The complete workflow is orchestrated through a custom-built Streamlit interface, allowing users to initiate research and inspect the results from one place.

## ✨ Key Features

### 🤖 Multi-Agent Research Pipeline

- Specialized Search, Reader, Writer, and Critic components.
- Sequential orchestration of the research process.
- Separate responsibilities for information retrieval, extraction, generation, and evaluation.

### 🔎 Intelligent Web Research

- Web search powered by Tavily.
- Retrieval of relevant search results and URLs.
- Web content extraction using multiple parsing and extraction libraries.

### 🧠 AI-Powered Report Generation

- Context-based report generation.
- Structured research findings and explanations.
- LLM-powered synthesis of extracted information.

### 🎯 Automated Quality Evaluation

- Dedicated Critic Chain.
- Report quality assessment.
- Feedback and improvement suggestions.
- Quality scoring as part of the review process.

### 🖥️ ORBIT Interactive Dashboard

- Modern dark-themed SaaS-style interface.
- Dedicated agent status cards.
- Visual pipeline progress and execution stages.
- Research report viewer.
- Expandable sections for inspecting agent outputs.
- Report download functionality.
- Session-state handling to preserve research results.
- Error handling for pipeline execution.

## 🖥️ The ORBIT Interface

ORBIT provides a centralized dashboard for interacting with the research pipeline.

The interface is designed around the complete research lifecycle, making it easier to follow the execution of individual agents and inspect the final result.

**Dashboard capabilities:**

| Component          | Description                                        |
| ------------------ | -------------------------------------------------- |
| Research Input     | Enter the topic you want to investigate.           |
| Agent Status Cards | Inspect the status of individual research stages.  |
| Progress Tracking  | Follow pipeline execution through its stages.      |
| Agent Outputs      | Expand sections to inspect intermediate results.   |
| Research Viewer    | Read the generated research report.                |
| Report Download    | Download the generated report.                     |
| Error Handling     | Display execution errors without silently failing. |

## 🏗️ System Architecture

ORBIT follows a modular, multi-agent architecture.

```text
                   ┌──────────────────────────┐
                   │       USER INPUT         │
                   │      Research Topic      │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │       ORBIT UI           │
                   │       Streamlit          │
                   │         app.py           │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │    RESEARCH PIPELINE     │
                   │       pipeline.py        │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │       SEARCH AGENT       │
                   │     Tavily Web Search    │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │       READER AGENT       │
                   │   URL Content Extraction │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │       WRITER CHAIN       │
                   │    Research Generation  │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │       CRITIC CHAIN       │
                   │    Quality Evaluation   │
                   └────────────┬─────────────┘
                                │
                   ┌────────────▼─────────────┐
                   │       FINAL REPORT       │
                   │   Report + Feedback      │
                   └──────────────────────────┘
```

### Agent Responsibilities

| Agent / Component | Responsibility                                                    |
| ----------------- | ----------------------------------------------------------------- |
| 🔎 Search Agent   | Discovers relevant information and source URLs using Tavily.      |
| 📖 Reader Agent   | Extracts useful content from relevant web pages.                  |
| ✍️ Writer Chain   | Generates a structured research report from gathered information. |
| 🎯 Critic Chain   | Evaluates the report and provides feedback and a quality score.   |

## 🔄 How ORBIT Works

The research pipeline executes the following stages:

**1. Topic Input**

The user enters a research topic through the ORBIT dashboard.

**2. Web Search**

The Search Agent uses Tavily to discover relevant web pages and collect search results.

**3. Content Extraction**

The Reader Agent processes relevant URLs and extracts readable information using the available scraping and extraction tools.

**4. Report Generation**

The Writer Chain synthesizes the extracted research material into a comprehensive, structured report.

**5. Quality Evaluation**

The Critic Chain reviews the generated report and provides an evaluation with improvement suggestions.

**6. Final Output**

ORBIT presents the research report and evaluation in the Streamlit interface, with report download support.

## 🛠️ Technology Stack

| Technology         | Purpose                              |
| ------------------ | ------------------------------------ |
| Python             | Core application development         |
| LangChain          | Agent and chain orchestration        |
| OpenAI GPT-4o-mini | LLM-powered reasoning and generation |
| Streamlit          | Interactive ORBIT dashboard          |
| Tavily API         | Web search and information retrieval |
| BeautifulSoup4     | HTML parsing                         |
| Trafilatura        | Main article content extraction      |
| Readability-lxml   | Readable web-page extraction         |
| Python-dotenv      | Environment variable management      |
| Rich               | Terminal output formatting           |

## 📁 Project Structure

```text
ORBIT/
│
├── app.py                       # ORBIT Streamlit dashboard
├── main.py                      # Command-line entry point
├── requirements.txt             # Project dependencies
├── README.md                    # Project documentation
├── LICENSE                      # MIT License
├── .env                         # API credentials (not committed)
├── .gitignore                   # Git ignore rules
│
├── demo.excalidraw              # System architecture diagram
│
└── src/
    ├── __init__.py
    │
    ├── agents/
    │   ├── __init__.py
    │   └── agents.py             # Search, Reader, Writer, Critic
    │
    ├── tools/
    │   ├── __init__.py
    │   └── tools.py              # Web search and scraping tools
    │
    └── pipelines/
        ├── __init__.py
        └── pipeline.py           # Research pipeline orchestration
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11 or higher
- OpenAI API key
- Tavily API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ORBIT.git

cd ORBIT
```

### 2. Create a Virtual Environment

**Using Conda:**

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
```

**Alternatively, using venv:**

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys:

- [OpenAI API Platform](https://platform.openai.com/api-keys)
- [Tavily API](https://tavily.com/)

**Security:** Never upload your `.env` file or expose API credentials in your GitHub repository.

## ▶️ Running ORBIT

### Launch the Streamlit Dashboard

```bash
streamlit run app.py
```

Open the local application:

```text
http://localhost:8501
```

Enter a research topic and start the research pipeline.

### Run Through the Command Line

```bash
python main.py
```
