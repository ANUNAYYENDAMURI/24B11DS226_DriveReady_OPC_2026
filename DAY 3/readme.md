# Task 3 – MarketMind: AI Marketing Strategy Assistant

## 1. Project Overview

MarketMind is an AI-based Marketing Strategy Assistant designed to help small businesses, startups, and entrepreneurs improve their marketing activities.

It uses a Large Language Model (LLM) through Groq and LangChain to answer marketing-related questions, suggest promotional ideas, identify target audiences, recommend social media platforms, and create advertising captions.

This task demonstrates conversation history, prompt templates, CSV-based testing, LangChain agent creation, and temperature comparison.

## 2. Objectives

- Build a marketing assistant using LangChain and Groq.
- Generate practical marketing suggestions for different businesses.
- Maintain conversation history so the assistant can refer to previous messages.
- Test chatbot responses using questions stored in a CSV file.
- Create a LangChain agent.
- Compare LLM responses using different temperature settings.
- Understand the difference between Plain Code, One LLM Call, and Agent architectures.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development and execution environment |
| LangChain | Prompt templates, chains, and agent creation |
| Groq | Provides access to the language model |
| openai/gpt-oss-120b | LLM used by the chatbot |
| CSV | Stores chatbot test questions and expected keywords |

## 4. API Key Configuration

The project uses a Groq API key stored securely in Google Colab Secrets.

Steps:
1. Open the Secrets panel in Google Colab.
2. Add a secret named `GROQ_API_KEY`.
3. Paste your Groq API key as its value.
4. Enable notebook access to the secret.

The code retrieves the API key using:

```python
from google.colab import userdata
import os

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
```

**Note:** Do not share or publish your API key.

## 5. Main Components

### 5.1 LLM Initialization

The project initializes the Groq chat model using LangChain.

```python
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)
```

Temperature controls the variation in generated responses. A lower value generally produces more consistent answers, while a higher value allows more variation.

### 5.2 System Prompt

The system prompt defines the assistant's role, purpose, capabilities, rules, and response format.

MarketMind can:
- Suggest marketing strategies.
- Identify target audiences.
- Recommend social media platforms.
- Create promotional captions.
- Suggest affordable marketing methods.
- Improve brand awareness and customer engagement.

It must not guarantee business success or invent statistics. Responses should be friendly, simple, and under 100 words.

### 5.3 Prompt Template and LLM Chain

`ChatPromptTemplate` organizes the system message, conversation history, and current user question.

`MessagesPlaceholder("history")` provides a place for previous conversation messages.

`StrOutputParser()` converts the model output into a string.

The chain is created as follows:

```python
chain = prompt | llm | StrOutputParser()
```

### 5.4 Conversation History

The `ask()` function sends the user's question to the chain and stores both the question and answer in the `history` list.

This allows MarketMind to refer to earlier details during the current notebook session.

**Example:**

- User: My business name is FreshBake. I sell cakes and bakery products.
- User: What is my business name?
- MarketMind: FreshBake.

The conversation history is stored in memory while the notebook session is active. It is not permanent storage.

### 5.5 CSV-Based Testing

The project automatically creates a file named `tests.csv`.

It contains two columns:

| Column | Description |
|---|---|
| question | Question given to MarketMind |
| must_include | Keyword expected in the response |

The `run_tests()` function:

1. Opens the CSV file.
2. Reads each test question.
3. Sends each question to the LLM without previous conversation history.
4. Checks whether the expected keyword appears in the answer.
5. Displays PASS or FAIL and calculates the pass percentage.

**Note:** This is a basic keyword-based test. A response may be correct but still fail if it uses a different word or phrase.

### 5.6 LangChain Agent

The project creates an agent using:

```python
agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM
)
```

The agent receives a marketing question and generates a response.

The current agent has an empty tools list. It demonstrates agent creation, but it cannot independently search the web, access analytics, or publish marketing campaigns.

### 5.7 Temperature Comparison

Two LLM configurations are used:

| Configuration | Temperature |
|---|---|
| First LLM | 0.3 |
| Second LLM | 1.0 |

The same test questions are run with the higher-temperature chain to observe differences in response variation.

The output can differ between runs because language model responses are not guaranteed to be identical.

## 6. Architecture Classification

The project classifies tasks into three approaches.

| Task | Architecture | Reason |
|---|---|---|
| Calculating total marketing cost | Plain Code | Python performs exact mathematical calculations. |
| Answering a marketing FAQ | One LLM Call | One model call generates an answer from the prompt and available context. |
| Creating a promotional caption | One LLM Call | The model generates the requested content. |
| Researching competitors and preparing a campaign using external tools | Agent | A multi-step workflow can use tools and make decisions based on their results. |

The current notebook demonstrates agent creation, but does not implement external tools for competitor research or campaign publishing.

## 7. How to Run the Project

1. Open the notebook in Google Colab.
2. Add your Groq API key to Colab Secrets using the name `GROQ_API_KEY`.
3. Run the installation and initialization cell.
4. Run the prompt and chain creation cell.
5. Run the conversation history examples.
6. Run the CSV creation and testing cell.
7. Run the LangChain agent cell.
8. Run the temperature comparison cell.
9. Review the architecture classification.

Run the notebook cells in order. The CSV creation code must run before the test function reads `tests.csv`.

## 8. Sample Questions

Try the following questions with MarketMind:

- Suggest marketing ideas for a clothing store.
- Which social media platforms are suitable for a bakery?
- Who is the target audience for organic skincare?
- Give me a promotional caption for a coffee shop.
- Suggest affordable marketing ideas for a small business.
- How can I improve brand awareness?
- Suggest a marketing strategy for college students.
- How can I attract more customers?

## 9. Limitations

- The assistant does not access live market research or real-time advertising data.
- Marketing suggestions are generated from the model's knowledge and the information provided by the user.
- The chatbot does not guarantee sales, profits, or business success.
- Conversation history is maintained only in the current notebook session.
- The CSV tests use keyword matching and do not fully evaluate the quality of an answer.
- The current agent has no external tools or integrations.

## 10. Conclusion

Task 3 extends the MarketMind project by using LangChain prompt templates, conversation history, CSV-based testing, agent creation, and temperature comparison.

It demonstrates how an LLM can support small businesses by generating simple and practical marketing suggestions. It also introduces different application architectures: Plain Python Code, One LLM Call, and Agent.
