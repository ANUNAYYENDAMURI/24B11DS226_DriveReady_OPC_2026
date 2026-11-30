# Task 5 – MarketMind: AI Marketing Strategy Assistant

## 1. Project Overview

MarketMind is an AI Marketing Strategy Assistant developed for small businesses, startups and entrepreneurs.

The main objective of this task is to improve MarketMind by adding a knowledge base using ChromaDB, Retrieval-Augmented Generation (RAG), conversation memory and an AI agent with multiple tools.

It helps business owners get marketing suggestions, calculate estimated marketing costs, find suitable platforms and save campaign details in Google Sheets.

## 2. Objectives

- Build a marketing FAQ knowledge base using ChromaDB.
- Implement Retrieval-Augmented Generation (RAG).
- Retrieve relevant information based on user questions.
- Maintain separate conversation history for different users.
- Create an AI agent using LangChain.
- Integrate marketing tools with the agent.
- Store campaign details in Google Sheets.
- Test the agent using different questions and scenarios.

## 3. Technologies Used

- **Python:** Main programming language.
- **Google Colab:** Development environment.
- **Groq API:** Provides the language model.
- **LangChain:** Used to build the AI agent and tools.
- **ChromaDB:** Stores and retrieves FAQ information.
- **Pydantic:** Validates campaign information.
- **Google Sheets:** Stores marketing campaign requests.
- **CSV:** Used for testing the agent.

## 4. LLM Initialization

The project uses the Groq-hosted `openai/gpt-oss-120b` model through LangChain.

The API key is securely accessed from Google Colab Secrets using `GROQ_API_KEY`.

The model is initialized with a temperature of 0.2 to generate consistent and useful responses.

## 5. Google Sheets Integration

Google Sheets is connected using `gspread` and Google authentication.

A spreadsheet named **MarketMind Campaign Requests** is used to store campaign information.

The sheet contains the following fields:

- Business Name
- Business Type
- Marketing Service
- Number of Platforms
- Budget
- Marketing Goal
- Campaign Date
- Estimated Total Cost

## 6. Marketing Services and Platform Recommendations

The project contains four marketing services with illustrative costs:

| Marketing Service | Cost per Platform |
|---|---:|
| Social Media Marketing | Rs 2,000 |
| Content Creation | Rs 1,500 |
| Email Marketing | Rs 1,000 |
| Digital Advertising | Rs 3,000 |

Platform recommendations are provided based on business type.

Examples:

- Clothing Store – Instagram and Facebook.
- Bakery – Instagram, Facebook and WhatsApp.
- Restaurant – Instagram, Facebook and Google Business Profile.
- Skincare – Instagram and YouTube.
- Technology – LinkedIn, YouTube and Instagram.

These values are predefined project data and are not live market prices.

## 7. Campaign Data Validation

A Pydantic model named `MarketingCampaign` is created to validate campaign details.

It checks:

- Business name
- Business type
- Marketing service
- Number of platforms
- Campaign budget
- Marketing goal
- Campaign date

It ensures that the number of platforms is at least one and the budget is greater than zero.

## 8. Marketing Tools

Four tools are integrated into the MarketMind agent.

### a) `get_marketing_cost`

Calculates the estimated cost based on the selected marketing service and number of platforms.

### b) `recommend_platforms`

Suggests suitable social media platforms based on the type of business.

### c) `log_campaign`

Validates campaign details and saves the campaign information into Google Sheets when the user explicitly requests it.

### d) `search_marketing_faq`

Searches the ChromaDB knowledge base and retrieves relevant information for general marketing questions.

## 9. ChromaDB Knowledge Base

ChromaDB is used to store frequently asked questions and information about MarketMind.

The knowledge base includes:

- Project overview
- Project purpose
- Target audience
- Marketing platform selection
- Bakery marketing
- Content creation
- Marketing budget
- Marketing services
- Campaign planning
- Marketing goals
- Cost information
- Project limitations

The FAQ information is stored as documents with unique IDs.

## 10. Retrieval-Augmented Generation (RAG)

RAG stands for Retrieval-Augmented Generation.

It allows the application to retrieve relevant information from the stored knowledge base before generating an answer.

In this project:

1. The user asks a marketing-related question.
2. The question is sent to the ChromaDB collection.
3. ChromaDB retrieves relevant FAQ documents.
4. The retrieved information is passed to the AI agent.
5. The agent generates an answer using the available information.

This helps MarketMind answer questions using its predefined project knowledge.

## 11. Conversation Memory

The project uses `InMemorySaver()` to maintain conversation memory.

Different thread IDs are used for different users.

For example:

- `owner1` represents a bakery owner.
- `owner2` represents a clothing store owner.
- `faq1` represents a separate FAQ conversation.

Each thread maintains its own conversation history.

This allows the assistant to remember previous messages within the same conversation without mixing information between different users.

## 12. Agent Creation

The MarketMind agent is created using LangChain's `create_agent()` function.

It is provided with four tools:

- `get_marketing_cost`
- `recommend_platforms`
- `log_campaign`
- `search_marketing_faq`

The agent selects the appropriate tool based on the user's question.

It also follows a system prompt that instructs it to provide practical marketing suggestions, avoid invented statistics and never guarantee business results.

## 13. Testing and Evaluation

The project includes different testing scenarios.

### Conversation Testing

Checks whether the agent remembers the business type within the same conversation.

### RAG Testing

Checks whether the agent retrieves relevant information from the FAQ knowledge base.

### Out-of-Scope Testing

Tests questions that are outside the project's supported features.

### CSV Testing

A `tests.csv` file is created automatically.

It contains questions and expected keywords. The agent's responses are checked against those keywords to calculate a basic evaluation score.

### Campaign Saving Testing

Tests whether campaign information is validated and saved successfully in Google Sheets.

## 14. Agent Execution and Tool Call Tracking

The project uses agent message tracing to inspect the execution process.

It displays the messages generated during agent execution and counts:

- AI messages
- Tool messages

This helps understand how the agent interacts with the available tools.

These counts represent message counts and may not exactly equal the number of underlying model API requests.

## 15. How to Run the Project

1. Open Google Colab.
2. Create a new notebook.
3. Add the Groq API key to Google Colab Secrets with the name `GROQ_API_KEY`.
4. Copy the complete Task 5 Python code into a cell.
5. Run the code.
6. Complete Google authentication when requested.
7. Allow the application to connect to Google Sheets.
8. Test the marketing FAQ, cost calculation and platform recommendation features.
9. Test campaign saving.
10. Use the interactive chat to ask marketing questions.
11. Type `exit` to stop the conversation.

## 16. Sample Questions

- What is MarketMind?
- I own a bakery. Which platforms should I use?
- How much does social media marketing cost on two platforms?
- What are the marketing services available?
- How can I increase brand awareness?
- Can MarketMind guarantee sales?
- Save a marketing campaign for my business.

## 17. Limitations

- Marketing costs are predefined illustrative values.
- Platform recommendations are based on predefined business categories.
- The FAQ knowledge base contains predefined information.
- ChromaDB's default embedding function may download its embedding model during first use.
- Conversation memory is maintained in the active application session and is not permanent storage.
- Google Sheets authentication is required to save campaign details.
- The application does not provide live competitor analysis or automatically publish advertisements.
- The CSV evaluation uses keyword matching, so it may not perfectly measure answer quality.

## 18. Conclusion

Task 5 improves MarketMind by integrating ChromaDB, RAG, conversation memory and an AI agent with multiple tools.

The application can retrieve marketing information, recommend platforms, calculate estimated costs, maintain separate user conversations and save campaign details in Google Sheets.

This task demonstrates how an AI assistant can combine a language model, knowledge retrieval, memory and external tools to provide useful marketing support for small businesses.
