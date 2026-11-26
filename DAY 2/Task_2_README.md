# Task 2 – MarketMind: AI Marketing Strategy Assistant

## Project Description

MarketMind is a command-line AI marketing strategy assistant built with Python and the Groq API. It uses the OpenAI Python client with Groq's OpenAI-compatible API endpoint and the `openai/gpt-oss-120b` model.

The assistant helps small businesses and startups brainstorm marketing strategies, identify target audiences, promote products, and improve brand awareness. The notebook also demonstrates Python concepts such as dictionaries, JSON conversion, functions, default arguments, decorators, exception handling, and conversation history.

## Objectives

- Demonstrate how to call a Groq-hosted language model from Python.
- Use a system prompt to define the assistant's role and response rules.
- Generate practical marketing suggestions for small businesses.
- Demonstrate dictionaries and JSON data handling.
- Calculate illustrative marketing service costs using functions.
- Maintain recent conversation history during a chatbot session.
- Handle API rate-limit and connection errors.

## Technologies and Libraries

- **Python** – Main programming language.
- **OpenAI Python SDK** – Sends chat-completion requests.
- **Groq API** – Provides access to the language model.
- **Google Colab** – Notebook environment.
- **json** – Converts Python dictionaries to JSON strings and back.
- **functools** – Preserves function metadata when using the logging decorator.

## Main Components

### 1. Package Installation and Imports

The notebook installs the OpenAI Python package and imports the required modules:

```python
!pip install -q openai
```

It uses `google.colab.userdata` to read the API key from Colab Secrets.

### 2. Groq API Configuration

The client is configured with the Groq API endpoint:

```python
client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)
```

The API key must be stored in Google Colab Secrets with the exact name `GROQ_API_KEY`. Do not hardcode the key or upload it to GitHub.

### 3. Basic LLM Interaction

The first request sends a system message and a user message to the model. The example asks for a marketing strategy for a new clothing store.

### 4. System Prompt

The `SYSTEM` prompt defines MarketMind as a professional marketing strategy assistant. It guides the model to:

- Suggest marketing strategies.
- Help identify target audiences.
- Recommend social media marketing approaches.
- Generate promotional content.
- Suggest affordable advertising ideas.
- Support brand-awareness planning.

It also instructs the assistant not to guarantee profits, create misleading advertisements, or invent market statistics.

### 5. Marketing Services Dictionary

The `MARKETING_SERVICES` dictionary stores illustrative service names and estimated costs in rupees:

| Marketing service | Example estimate |
|---|---:|
| Social media marketing | ₹2,000 |
| Content creation | ₹1,500 |
| Email marketing | ₹1,000 |
| Digital advertising | ₹3,000 |

The `.get()` method is used to safely check whether a service exists and return a fallback message if it does not.

**Note:** These amounts are sample values used to demonstrate Python dictionaries and calculations. They are not verified market prices or quotations.

### 6. Campaign Details and JSON

A `campaign` dictionary stores sample campaign information, including the business name, selected service, number of platforms, budget, and urgency.

The notebook uses:

- `json.dumps()` to convert a Python dictionary into a JSON string.
- `json.loads()` to convert the JSON string back into a Python dictionary.

### 7. Function with Default Arguments

The `get_marketing_cost()` function calculates an illustrative total cost using the selected service and number of platforms. The `platforms` argument defaults to `1`.

### 8. Decorator and Logging

The `log_call` decorator wraps the cost-calculation function and prints the function name, arguments, and returned result. The `functools.wraps` decorator preserves the original function's metadata.

### 9. Chat History and Memory

The `history` list stores the system prompt and the user's messages and assistant responses. The `chat()` function sends the system prompt together with recent conversation messages to the model.

`MAX_TURNS = 8` limits the amount of recent conversation history included in each request. This is in-session conversation history, not permanent memory.

### 10. Error Handling

The chatbot handles two API errors:

- `RateLimitError`: Displays a message if the API rate limit is reached.
- `APIConnectionError`: Displays a message if the client cannot connect to the API.

### 11. Continuous Chatbot Interaction

A `while` loop repeatedly accepts user input and displays the assistant's response. Enter `bye`, `exit`, or `quit` to stop the chatbot.

## How to Run in Google Colab

1. Open the Task 2 notebook in Google Colab.
2. Open the **Secrets** panel using the key icon.
3. Add a secret named `GROQ_API_KEY`.
4. Paste your Groq API key as the secret value.
5. Enable notebook access to the secret.
6. Run the notebook cells from top to bottom.
7. When the chatbot starts, enter a marketing question.
8. Type `bye`, `exit`, or `quit` to end the conversation.

## Sample Inputs

Try these questions when the chatbot is running:

```text
I want to start an online clothing store with a budget of Rs. 5000.
My target customers are college students. Suggest a marketing strategy.

Which social media platforms are suitable for a new bakery?

Create an Instagram promotional caption for my coffee shop.

How can I improve sales for my small online business?

Suggest affordable ways to build brand awareness for a new product.
```

## Project Structure

```text
MarketMind/
│
├── task_2.ipynb       # Task 2 Google Colab notebook
└── README.md          # Project documentation
```

## Important Notes and Limitations

- The notebook uses the Groq API through the OpenAI-compatible client.
- A valid Groq API key and internet connection are required.
- The chatbot generates suggestions; it does not run advertisements, manage social media accounts, or access live sales and market data.
- The service-cost dictionary contains illustrative values only.
- Conversation history is stored in the Python list while the notebook session is running. It is not saved as permanent user memory.
- The chatbot's rules guide model responses but do not guarantee that every generated suggestion will be correct or suitable. Review suggestions before using them in a real business.

## Conclusion

Task 2 demonstrates how to build an interactive marketing assistant using Python, the OpenAI SDK, and the Groq API. It combines LLM interaction with Python programming concepts such as dictionaries, JSON, functions, decorators, conversation history, and exception handling. The result is an educational prototype that can help users explore marketing ideas for small businesses and startups.
