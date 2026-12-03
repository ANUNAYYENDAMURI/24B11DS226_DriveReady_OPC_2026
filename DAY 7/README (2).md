# MarketMind – Agentic AI Marketing Campaign Assistant

## Project Overview

MarketMind is an Agentic AI Marketing Assistant designed to help small businesses and startups create practical and affordable digital marketing campaigns.

It uses Large Language Models (LLMs) and LangGraph to understand business requirements, generate marketing strategies, and obtain human approval before saving campaign details.

## Objectives

- Understand business requirements through natural language.
- Extract important marketing information using structured output.
- Generate suitable marketing campaign strategies.
- Allow business owners to approve or reject generated campaigns.
- Save only approved marketing campaigns in a CSV file.

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- Pydantic
- CSV
- Python-dotenv

## Project Structure

```text
MarketMind/
├── main.py
├── graph.py
├── tools.py
├── .env
└── data/
    └── campaigns.csv
```

## Task Implementation

### 1. LLM Configuration – `tools.py`

- Configures the Groq LLM using `ChatGroq`.
- Loads the API key from the `.env` file.
- Uses the `openai/gpt-oss-20b` model.
- Provides a function to save approved marketing campaigns into a CSV file.

### 2. Structured Output and State Management – `graph.py`

- Uses Pydantic to define the `MarketingCampaign` model.
- Extracts business name, business type, budget, target audience, platforms, and campaign goals.
- Uses LangGraph `StateGraph` to manage the workflow.
- Maintains campaign information using `MarketingState`.

### 3. Human-in-the-Loop Approval

- Uses LangGraph's `interrupt()` function to pause execution.
- Displays the generated campaign for business owner review.
- Accepts approval or rejection.
- Uses conditional edges to decide the next execution step.

### 4. Campaign Management

- If approved, the campaign is saved using `save_campaign()`.
- If rejected, the workflow moves to the decline node.
- Rejected campaigns are not saved.

### 5. Main Execution – `main.py`

- Accepts business requirements through terminal input.
- Invokes the LangGraph workflow.
- Detects interruptions and requests human approval.
- Resumes execution using `Command(resume=answer)`.
- Displays the final response.

## Workflow

1. Business owner enters marketing requirements.
2. MarketMind extracts the requirements.
3. The LLM generates a marketing campaign.
4. The graph pauses for human approval.
5. The owner approves or rejects the campaign.
6. Approved campaigns are saved in `data/campaigns.csv`.
7. Rejected campaigns are declined without saving.

## Installation and Setup

### Step 1: Install dependencies

```bash
pip install langgraph langchain langchain-groq pydantic python-dotenv
```

### Step 2: Configure the API key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Do not commit your actual API key to GitHub. Add `.env` to `.gitignore`.

### Step 3: Run the application

```bash
python main.py
```

## Sample Input

```text
I own an automobile showroom.
My marketing budget is Rs 15000 for 30 days.
My target audience is people aged 22-40.
I want to promote my showroom using Instagram,
Facebook and Google Ads.
My goal is to increase brand awareness and sales.
```

## Expected Output

MarketMind generates a marketing campaign containing:

- Business details
- Target audience
- Marketing platforms
- Campaign duration
- Budget allocation
- Marketing strategy
- Creative content ideas

The business owner is then asked to approve or reject the campaign.

**If approved:** Campaign details are saved in the CSV file.

**If rejected:** The campaign is not saved.

## Key Concepts Learned

- Large Language Models (LLMs)
- Prompt Engineering
- Structured Output using Pydantic
- LangGraph `StateGraph`
- State Management
- Human-in-the-Loop (HITL)
- Interrupt and Resume
- Conditional Routing
- CSV File Handling

## Conclusion

MarketMind demonstrates how Agentic AI workflows can automate marketing campaign generation while keeping humans involved in important decisions.

The project combines Groq, LangChain, and LangGraph to create a structured marketing workflow with human approval and campaign storage.

## Important Implementation Note

This README describes the terminal-based LangGraph implementation. The graph must be compiled with a checkpointer, and the same `thread_id` must be used when resuming an interrupted workflow. `InMemorySaver` stores checkpoints only in memory, so checkpoint history is lost when the process stops.
