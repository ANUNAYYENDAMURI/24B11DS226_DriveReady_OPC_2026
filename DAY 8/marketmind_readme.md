# MarketMind – Agentic AI Marketing Assistant

MarketMind is an Agentic AI-based marketing assistant designed to help small businesses and startups create effective and affordable marketing strategies. Utilizing a multi-agent architecture orchestrated by **LangGraph**, MarketMind understands business requirements, generates tailored marketing strategies, suggests suitable digital platforms, allocates budgets, and creates promotional content—all with a human-in-the-loop approval step before saving the final campaign.

## 🎯 Objectives

* **Understand Business Requirements:** Extract key details from natural language prompts.
* **Identify Target Audience:** Pinpoint ideal customer demographics and segments.
* **Generate Marketing Strategies:** Craft actionable, tailored campaign plans.
* **Recommend Platforms:** Suggest high-ROI digital marketing channels based on business type.
* **Allocate Budgets:** Distribute funds effectively across chosen platforms.
* **Create Promotional Content:** Generate ready-to-use social media copy and ad ideas.
* **Persist Approved Campaigns:** Save finalized, owner-approved campaigns for future reference.

## 🛠️ Technologies Used

* **Language:** Python
* **AI & Orchestration:** LangChain, LangGraph, Groq API
* **Vector Database:** ChromaDB
* **Data Validation & Storage:** Pydantic, CSV
* **Environment Management:** `python-dotenv`

## 🏗️ Project Architecture

MarketMind operates through a coordinated team of specialized AI agents and human-in-the-loop checkpoints:

1. **Sales Agent:** Collects and extracts structured business information (business name, type, product/service, budget, target audience, duration, and goals).
2. **Marketing Agent:** Generates comprehensive marketing strategies, platform recommendations, budget allocations, and promotional content based on extracted data.
3. **Supervisor Agent:** Manages the overall state and workflow, dynamically routing tasks to the appropriate agent.
4. **Owner Approval (Human-in-the-Loop):** Pauses execution to present the generated campaign to the business owner for review, approval, or rejection.
5. **Operations Agent:** Saves approved marketing campaigns into a local CSV database.
6. **Decline Agent:** Gracefully handles scenarios where the business owner rejects the proposed campaign.

### 🔧 Tools (`tools.py`)

The agents utilize the following custom tools to perform their tasks:

* `search_faq()`: Queries marketing best practices and domain knowledge stored in ChromaDB.
* `calculate_budget_allocation()`: Computes optimal budget distribution across recommended platforms.
* `get_platform_suggestions()`: Recommends suitable digital marketing channels tailored to the specific business type.
* `save_campaign()`: Appends approved campaign details into `data/campaigns.csv`.

## 🔄 Project Workflow

```text
[Business Owner Input] 
       │
       ▼
[Sales Agent] ──(Extracts Requirements)──► [Supervisor Agent]
                                                  │
                                                  ▼
[Owner Approval] ◄──(Generates Campaign)── [Marketing Agent]
       │
       ├──► (Approved) ──► [Operations Agent] ──► Saves to campaigns.csv ──► [End]
       │
       └──► (Rejected) ──► [Decline Agent] ───────────────────────────────► [End]
```

1. The business owner inputs their marketing requirements.
2. The **Sales Agent** extracts and structures the business details.
3. The **Supervisor Agent** routes the structured data to the **Marketing Agent**.
4. The **Marketing Agent** builds a complete marketing campaign using its suite of tools.
5. The workflow pauses for **Owner Approval** to review the generated plan.
6. If **approved**, the **Operations Agent** saves the campaign to `data/campaigns.csv`.
7. If **rejected**, the **Decline Agent** handles the rejection and concludes the run.

## 📂 Project Structure

```text
MarketMind/
│
├── main.py              # Entry point for running the application
├── agents.py            # Definitions and prompts for individual AI agents
├── team.py              # LangGraph state graph, routing, and supervisor setup
├── tools.py             # Custom tools (ChromaDB search, budget calculator, CSV saver)
├── requirements.txt     # Project dependencies
├── .env                 # Environment variables (API keys & model config)
│
└── data/
    ├── campaigns.csv    # Storage for approved marketing campaigns
    └── chroma/          # Local ChromaDB vector store directory
```

## 🚀 Installation and Execution

### Step 1: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 2: Activate the Virtual Environment

* **Windows:**
  ```bash
  venv\Scripts\activate
  ```
* **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

### Step 3: Install Dependencies

```bash
pip install langchain langchain-groq langgraph chromadb python-dotenv pydantic typing-extensions
```

*(Alternatively, if using a requirements file: `pip install -r requirements.txt`)*

### Step 4: Configure Environment Variables

Create a `.env` file in the root directory and add your Groq API credentials:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

### Step 5: Run the Application

```bash
python main.py
```

## 💡 Sample Usage

### Sample Input

```text
Owner: Create a 30-day marketing campaign for an automobile detailing business.

Budget: Rs. 15000
Target Audience: Local car owners
Platforms: Instagram, Facebook and Google Ads
Goal: Increase brand awareness and customer enquiries.
```

### Expected Output

The system will output a structured proposal containing:

* **Business Requirement Summary**
* **Tailored Marketing Strategy**
* **Target Audience Recommendations**
* **Platform Recommendations**
* **Marketing Budget Allocation** (e.g., percentage/rupee split across Instagram, Facebook, and Google Ads)
* **Promotional Social Media Content** (ad copy, captions, and post ideas)

Upon typing your approval in the terminal, the finalized campaign is automatically saved to `data/campaigns.csv`.

## 🎓 Key Learning Outcomes

* Designing and implementing **Multi-Agent AI Architectures**.
* Integrating **LangChain** tools with LLMs via the **Groq API**.
* Managing complex application states and conditional routing using **LangGraph**.
* Implementing **Supervisor-based coordination** and **Human-in-the-Loop** workflows.
* Utilizing **ChromaDB** for vector-based knowledge retrieval and **CSV** for structured data persistence.

## 📝 Conclusion

MarketMind demonstrates how multiple autonomous AI agents can collaborate to solve real-world business challenges. By automating requirement extraction, strategy formulation, budget planning, and content creation—while keeping humans in control of final decisions—it serves as a practical blueprint for building intelligent, production-ready agentic workflows.