# MarketMind – Task 6: Intent Classification and Conditional Routing

## Project Overview

MarketMind is a marketing strategy assistant designed to help small businesses and startups with basic marketing guidance and campaign planning.

In Task 6, the project uses **LangGraph** to identify the intent of a user's message and route it to the correct node. Based on the intent, the system handles campaign requests, answers marketing FAQs, or responds to other messages.

## Objectives

- Classify user messages into different intent categories.
- Route each message to the appropriate processing node.
- Answer marketing-related questions using a FAQ knowledge base.
- Retrieve FAQ information using ChromaDB.
- Calculate illustrative marketing service costs.
- Recommend suitable social media platforms.
- Save campaign details to Google Sheets.

## Technologies Used

- **Python** – Main programming language.
- **Google Colab** – Development environment.
- **Groq** – Provides access to the language model.
- **LangChain** – Builds the LLM-based agents and tools.
- **LangGraph** – Creates the workflow and conditional routing.
- **ChromaDB** – Stores and retrieves FAQ information.
- **Google Sheets** – Stores submitted campaign details.
- **Pydantic** – Validates structured campaign and intent data.

## Main Features

### 1. Intent Classification

The classifier identifies each message as one of three categories:

- `campaign` – The user wants to create, plan, or save a marketing campaign.
- `faq` – The user asks about MarketMind, marketing services, costs, platforms, or general marketing guidance.
- `other` – The message is a greeting or is unrelated to the marketing assistant.

### 2. Conditional Routing with LangGraph

After classification, LangGraph sends the message to the appropriate node:

- **Campaign node:** Handles campaign planning and saving.
- **FAQ node:** Answers marketing questions using the FAQ retrieval tool and other relevant tools.
- **Other node:** Handles greetings and unrelated questions.

### 3. FAQ Retrieval with ChromaDB

A predefined MarketMind FAQ knowledge base is stored in a ChromaDB collection. When a user asks a related question, the system searches the collection and uses the retrieved information to prepare an answer.

The FAQ knowledge base contains information about MarketMind, its purpose, target users, marketing services, platform selection, campaign planning, budgets, and limitations.

### 4. Marketing Tools

The agents can use tools to:

- Calculate illustrative costs for marketing services.
- Recommend platforms based on the type of business.
- Save campaign details to the Google Sheet named **MarketMind Campaign Requests**.

### 5. Campaign Data Validation

Pydantic is used to validate campaign information before it is saved. The campaign details include business information, service, platforms, budget, goal, and date.

### 6. Graph Testing and Streaming

The notebook tests normal and tricky user messages. It also uses graph streaming to display the workflow's intermediate steps.

## Workflow

```text
User Message
     |
     v
Intent Classification
     |
     v
Conditional Routing
     |
     +-------------------+-------------------+
     |                   |                   |
     v                   v                   v
 Campaign Node        FAQ Node           Other Node
     |                   |                   |
     v                   v                   v
Campaign Agent       FAQ Agent          General Reply
     |                   |
     v                   v
Calculate Cost,      Search FAQ and
Recommend Platforms  Retrieve Information
and Save Campaign
     |                   |
     +-------------------+-------------------+
                         |
                         v
                    Final Response
```

## Setup and Execution

1. Open the Task 6 notebook in Google Colab.
2. Install the required Python packages using the installation cell.
3. Add your Groq API key to Google Colab Secrets with the name `GROQ_API_KEY`.
4. Run the notebook cells in order.
5. Complete Google authentication when prompted so the notebook can access Google Sheets.
6. Run the graph tests or use the interactive chat loop.
7. To verify a saved campaign, open the Google Sheet named **MarketMind Campaign Requests**.

## Sample Inputs

### Campaign request

```text
I own a bakery called Sweet Treats Bakery. It is a small bakery and café selling cakes, pastries, cookies, and snacks. My budget is Rs. 5000. My goal is to increase brand awareness, attract more customers, and increase online orders. Please recommend two suitable platforms and create a campaign.
```

### FAQ request

```text
Which social media platforms are best for a bakery?
```

### Other request

```text
Hello!
```

## Expected Results

- Campaign-related messages are routed to the campaign node.
- Marketing questions are routed to the FAQ node.
- Greetings and unrelated messages are routed to the other node.
- The assistant can retrieve predefined FAQ information and use available marketing tools.
- Valid campaign details can be saved to Google Sheets.

## Important Notes and Limitations

- The FAQ knowledge base contains predefined information; it does not perform live market or competitor research.
- Marketing service costs are illustrative estimates and may not represent actual agency or advertising prices.
- Platform recommendations are general suggestions and should be adjusted to the business's audience and needs.
- The graph workflow in this task does not provide persistent conversation memory between separate graph invocations.
- Intent classification may need improvement when a message contains multiple or unclear requests.
- Campaign details are saved to Google Sheets only when the required information is provided and the save tool is called.

## Conclusion

Task 6 demonstrates how LangGraph can organize a marketing assistant using intent classification and conditional routing. By connecting separate campaign, FAQ, and other-message nodes, MarketMind can process different types of user requests through one workflow.
