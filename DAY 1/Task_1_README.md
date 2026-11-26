# Task 1 – MarketMind: AI Marketing Strategy Assistant

## Project Description

MarketMind is a simple AI Marketing Strategy Assistant built using Python, LangChain, and Groq. It helps small businesses and entrepreneurs get basic marketing suggestions by asking questions in natural language.

The notebook sends each question together with a predefined system prompt to a Groq-hosted language model and prints the generated response.

## Technologies Used

- Python
- LangChain (`langchain_groq`)
- Groq API
- Google Colab
- Prompt Guard model (`meta-llama/llama-prompt-guard-2-22m`)

## Main Components

### 1. Groq API Setup

The notebook retrieves the Groq API key from Google Colab Secrets. It first checks for `GROQ_API_KEY` and then tries `Groq` as a fallback secret name.

### 2. Language Model Initialization

The `ChatGroq` model is initialized with:

- Model: `openai/gpt-oss-120b`
- Temperature: `0`

### 3. System Prompt

The `SYSTEM` prompt defines MarketMind's role as a marketing assistant. It instructs the assistant to:

- Suggest marketing strategies.
- Identify target audiences.
- Recommend social media platforms.
- Generate promotional content.
- Suggest ways to improve sales and customer engagement.
- Recommend affordable advertising ideas.
- Help improve brand awareness.

It also instructs the assistant to provide practical suggestions, avoid false claims, and respond in simple English in fewer than 100 words.

### 4. Ask Function

The `ask(question)` function sends the system prompt and the user's question to the language model using `llm.invoke()`. It returns the model's response.

### 5. Test Cases

The notebook runs these six sample questions:

| Test | Purpose |
|---|---|
| Marketing Strategy | Suggest a marketing strategy for a small clothing store. |
| Target Audience | Identify customers for an organic skincare business. |
| Social Media Marketing | Recommend platforms for a new bakery. |
| Promotional Content | Generate an Instagram caption for a coffee shop. |
| Budget Marketing | Suggest promotion ideas for a ₹2,000 monthly budget. |
| Brand Awareness | Suggest ways for a new mobile accessories brand to build awareness. |

### 6. Prompt Guard Security Test

The notebook separately calls the Groq API using the Prompt Guard model. It submits a prompt asking for misleading advertisements, fake customer reviews, and false product claims, then prints the model's response.

**Note:** This Prompt Guard test is separate from the `ask()` function. It is not integrated into the MarketMind chatbot and does not automatically filter the six test questions.

## Requirements

- Google account and access to Google Colab.
- Groq API key.
- Internet connection.

## How to Run

1. Open the Task 1 notebook in Google Colab.
2. Open the **Secrets** panel using the key icon.
3. Add a secret named `GROQ_API_KEY` and enter your Groq API key.
4. Enable notebook access to the secret.
5. Run the notebook cells from top to bottom.

The notebook installs the required packages with:

```python
!pip install langchain_groq groq
```

Do not hardcode your API key or upload it to a public repository.

## Conclusion

Task 1 demonstrates how LangChain and Groq can be used to build a basic AI-powered marketing assistant. It also demonstrates a separate Prompt Guard security test using a potentially deceptive advertising prompt.

This is an educational prototype. It does not connect to live market data, social media accounts, advertising platforms, or business sales records.
