# 🌌 ORBIT — Autonomous Research Intelligence

An AI-powered multi-agent research system built with LangChain that autonomously researches topics, gathers information from the web, generates comprehensive reports, and evaluates their quality using specialized AI agents.

## 🌟 Features

- **Multi-Agent Architecture:** Specialized Search, Reader, Writer, and Critic agents.
- **Automated Web Research:** Intelligent web search using the Tavily API.
- **Smart Content Extraction:** Web scraping with multiple content extraction strategies.
- **AI-Powered Report Generation:** Automatically generates structured research reports.
- **Quality Evaluation:** Critic agent evaluates reports and provides scores and improvement suggestions.
- **Interactive Dashboard:** Modern Streamlit interface with agent status cards and research progress tracking.
- **Live Pipeline Tracking:** Follow the different stages of the research process.
- **Agent Output Inspection:** Expandable sections to inspect intermediate agent results.
- **Research Report Viewer:** Read the generated research report directly in the dashboard.
- **Pipeline Orchestration:** Seamless coordination of multiple agents through LangChain.

---

## 🏗️ Architecture

```text
┌─────────────────────────────────────────────────────┐
│                  ORBIT Streamlit UI                  │
│                 Interactive Dashboard                │
└──────────────────────┬──────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────┐
│                Research Pipeline                    │
│              Multi-Agent Orchestration              │
└──────────────────────┬──────────────────────────────┘
                       │
       ┌───────────────┼────────────────┐
       │               │                │
   ┌───▼───┐      ┌────▼────┐      ┌────▼────┐
   │Search │      │ Reader  │      │ Writer │
   │ Agent │      │ Agent   │      │ Chain  │
   └───┬───┘      └────┬────┘      └────▲────┘
       │               │                │
       └───────────────┼────────────────┘
                       │
             ┌─────────▼─────────┐
             │    Tools Layer    │
             │                   │
             │  • web_search     │
             │  • scrape_url     │
             │                   │
             └───────────────────┘
                       │
                ┌──────▼──────┐
                │   Critic    │
                │    Chain    │
                └──────┬──────┘
                       │
                ┌──────▼──────┐
                │ Final Report│
                │ + Evaluation│
                └─────────────┘
```

### Agent Responsibilities

- **Search Agent:** Discovers relevant information across the web using Tavily.
- **Reader Agent:** Extracts clean, readable content from relevant URLs.
- **Writer Chain:** Composes structured and professional research reports.
- **Critic Chain:** Evaluates reports and provides quality scores and improvement suggestions.

---

## 🛠️ Technologies Used

| Technology           | Purpose                                        |
| -------------------- | ---------------------------------------------- |
| **Python**           | Core application development                   |
| **LangChain**        | Multi-agent orchestration and chain management |
| **Groq API**         | Fast LLM inference for agents and chains       |
| **Streamlit**        | Interactive web dashboard                      |
| **Tavily API**       | Web search and information retrieval           |
| **BeautifulSoup4**   | HTML parsing and content extraction            |
| **Trafilatura**      | Web content extraction                         |
| **Readability-lxml** | Article content extraction                     |
| **Python-dotenv**    | Environment configuration management           |
| **Rich**             | Terminal output formatting                     |

---

## 📋 Prerequisites

- Python 3.11 or higher
- Groq API Key
- Tavily API Key
- Git

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ORBIT.git
cd ORBIT
```

### 2. Create Environment (Conda)

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
```

Or with venv:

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
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

Get your API keys from:

- [Groq Console](https://console.groq.com/keys)
- [Tavily API](https://tavily.com/)

**Security:** Never upload your `.env` file or expose API credentials in your GitHub repository.

---

## 💡 Usage

### Run with ORBIT Streamlit Dashboard (Recommended)

```bash
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

Enter a research topic and start the research process.

The dashboard allows you to:

- Track the progress of each research agent.
- Inspect intermediate agent outputs.
- View the generated research report.
- Review the Critic Agent's evaluation.

### Run as a Script

```bash
python main.py
```

Edit the `topic` variable in `main.py` to research different topics.

---

## 📁 Project Structure

```text
ORBIT/
│
├── app.py                      # ORBIT Streamlit dashboard
├── main.py                     # CLI entry point
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── LICENSE                     # License file
├── .gitignore                  # Git ignore rules
├── demo.excalidraw             # Architecture diagram
│
└── src/
    ├── __init__.py
    │
    ├── agents/
    │   ├── __init__.py
    │   └── agents.py            # Search, Reader, Writer, Critic agents
    │
    ├── tools/
    │   ├── __init__.py
    │   └── tools.py             # web_search, scrape_url tools
    │
    └── pipelines/
        ├── __init__.py
        └── pipeline.py          # Main research orchestration
```

---

## 🔄 Workflow

1. **User Input:** Enter a research topic through the ORBIT dashboard.
2. **Search Phase:** Search Agent discovers relevant information using Tavily.
3. **Reading Phase:** Reader Agent extracts content from relevant URLs.
4. **Writing Phase:** Writer Chain synthesizes findings into a structured report.
5. **Review Phase:** Critic Chain evaluates the report and provides feedback and scores.
6. **Output:** Display the final research report and evaluation in the dashboard.

---

## 📊 Example Output

ORBIT generates research reports containing:

- Comprehensive introduction and background.
- Key findings with detailed explanations.
- Organized research analysis.
- Conclusions and important takeaways.
- Quality evaluation and scores out of 10.

---

##
