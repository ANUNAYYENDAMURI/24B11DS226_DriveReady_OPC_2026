# Task 4 – MarketMind: AI Marketing Strategy Assistant

## 1. Project Overview

MarketMind is an AI-powered Marketing Strategy Assistant designed to help small businesses, startups, and entrepreneurs improve their marketing activities.

It uses Groq, LangChain, and Google Sheets to provide marketing suggestions, recommend suitable social media platforms, calculate marketing costs, and save campaign requests.

This task demonstrates how an AI agent can use external tools, validate user information, maintain conversation history, extract structured data, and perform actions using Google Sheets.

## 2. Objectives

- Build an AI marketing assistant using LangChain and Groq.
- Recommend suitable marketing platforms for different businesses.
- Calculate estimated marketing costs using Python tools.
- Collect and validate marketing campaign information.
- Save campaign details into Google Sheets.
- Maintain conversation history during chatbot interactions.
- Extract structured campaign information from normal text messages.
- Understand how tool names and descriptions affect agent behavior.
- Inspect model calls and tool calls using agent tracing.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development and execution environment |
| LangChain | Agent creation and tool integration |
| Groq | Provides access to the language model |
| openai/gpt-oss-120b | LLM used by the assistant |
| Google Sheets | Stores marketing campaign requests |
| gspread | Connects Python with Google Sheets |
| Pydantic | Validates campaign information |
| CSV / Python dictionaries | Organizes and manages data |

## 4. API Key and Google Sheets Configuration

### 4.1 Groq API Key

The project uses a Groq API key stored securely in Google Colab Secrets.

Steps:
1. Open the Secrets panel in Google Colab.
2. Add a secret named `GROQ_API_KEY`.
3. Paste your Groq API key as its value.
4. Enable notebook access to the secret.

The code retrieves the key using:

```python
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
```

Do not share or publish your API key.

### 4.2 Google Sheets Authentication

The project uses Google authentication and the `gspread` library to connect Python with Google Sheets.

```python
auth.authenticate_user()

creds, _ = default()
gc = gspread.authorize(creds)
```

A Google Sheet named **MarketMind Campaign Requests** is created to store campaign information.

The sheet contains the following columns:

- Business Name
- Business Type
- Service
- Platforms
- Budget
- Goal
- Date
- Total Cost

**Note:** The sheet should be created only once. For later executions, use `gc.open("MarketMind Campaign Requests")` instead of creating another sheet.

## 5. Main Components

### 5.1 LLM Initialization

The project initializes the Groq chat model using LangChain.

```python
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)
```

The model generates responses based on the user's questions and the system prompt.

Temperature controls response variation. A lower temperature generally produces more consistent answers.

### 5.2 Marketing Services Dictionary

A Python dictionary stores the example prices of different marketing services.

| Marketing Service | Example Cost (Rs.) |
|---|---:|
| Social Media Marketing | 2,000 |
| Content Creation | 1,500 |
| Email Marketing | 1,000 |
| Digital Advertising | 3,000 |

These values are illustrative project estimates, not actual market quotations.

### 5.3 Platform Recommendation Dictionary

Another dictionary stores suitable social media platforms for different business types.

Examples:

| Business Type | Recommended Platforms |
|---|---|
| Clothing Store | Instagram, Facebook |
| Bakery | Instagram, Facebook, WhatsApp |
| Restaurant | Instagram, Facebook, Google Business Profile |
| Skincare | Instagram, YouTube |
| Technology | LinkedIn, YouTube, Instagram |

If the business type is not listed, the system provides default platform recommendations.

### 5.4 Pydantic Data Validation

The `MarketingCampaign` class uses Pydantic to validate campaign information.

It collects:

- Business name
- Business type
- Marketing service
- Number of platforms
- Budget
- Marketing goal
- Campaign date

The `Literal` type restricts the service to the available marketing services.

The `Field` validations ensure that the number of platforms is at least 1 and the budget is greater than zero.

This helps prevent invalid campaign details from being saved.

## 6. Marketing Tools

The project creates three tools using LangChain's `@tool` decorator.

### 6.1 Get Marketing Cost

The `get_marketing_cost()` tool calculates the estimated cost of a marketing service.

It accepts:
- Marketing service
- Number of platforms

It retrieves the service price from the dictionary and multiplies it by the number of platforms.

**Example:**

Social Media Marketing = Rs. 2,000 per platform.

For 2 platforms:

Total Cost = 2 × 2,000 = Rs. 4,000.

### 6.2 Recommend Marketing Platforms

The `recommend_platforms()` tool suggests suitable social media platforms based on the business type.

**Example:**

Input: Bakery

Output: Instagram, Facebook, WhatsApp.

This helps businesses choose platforms suitable for their products and customers.

### 6.3 Log Campaign

The `log_campaign()` tool saves campaign information into Google Sheets.

It performs the following steps:

1. Receives campaign details.
2. Validates the information using Pydantic.
3. Calculates the estimated marketing cost.
4. Adds the campaign details to Google Sheets.
5. Returns a confirmation message.

The tool should be used only after all required information is collected and the user explicitly asks to save the campaign.

## 7. LangChain Agent

The project creates a LangChain agent using:

```python
agent = create_agent(
    model=llm,
    tools=[
        get_marketing_cost,
        recommend_platforms,
        log_campaign
    ],
    system_prompt=SYSTEM
)
```

The agent understands the user's request and decides which tool is required.

For example:

- For marketing cost questions, it uses `get_marketing_cost`.
- For platform recommendations, it uses `recommend_platforms`.
- For saving campaign details, it uses `log_campaign`.

This allows the chatbot to perform multiple steps instead of only generating text responses.

## 8. Conversation History

The `chat()` function maintains the conversation history using a Python list.

It stores previous user messages, AI responses, and tool interactions.

This allows MarketMind to remember business details and campaign requirements during the current session.

Example:

- User: My business name is FreshBake.
- User: I need social media marketing.
- User: How much will it cost for two platforms?

MarketMind can use the previous conversation to understand the user's requirements.

Conversation history is maintained during the active notebook session. It is not permanent storage.

## 9. Edge Case Testing

The project tests different situations to check whether the agent handles invalid or incomplete information.

Examples:

1. Asking about an unlisted marketing service such as influencer marketing.
2. Requesting a campaign without providing the required date.
3. Providing an invalid number of platforms, such as zero.
4. Asking for platform recommendations for an organic skincare business.

These tests help verify that the assistant handles unsupported services and missing or invalid information appropriately.

## 10. Structured Output

The project uses:

```python
structured_llm = llm.with_structured_output(
    MarketingCampaign
)
```

Structured output converts normal user messages into organized campaign information.

For example:

User message:

"Hi, I'm Ananya. I own a clothing store. I need social media marketing on 2 platforms, with a budget of Rs. 5000. My goal is brand awareness."

The model attempts to extract:

- Business Name: Ananya's business name must be provided separately if not stated.
- Business Type: Clothing Store
- Service: Social Media Marketing
- Platforms: 2
- Budget: Rs. 5000
- Goal: Brand Awareness

The output follows the Pydantic `MarketingCampaign` structure.

Structured extraction does not automatically save campaign information to Google Sheets. Saving is performed separately through the agent's `log_campaign` tool.

## 11. Tool Description Experiment

The project creates a temporary tool named `tool1` with a vague description.

```python
@tool
def tool1(business_type: str) -> str:
    """does stuff"""
```

An agent is created using this tool instead of the properly named `recommend_platforms` tool.

This experiment demonstrates the importance of meaningful tool names and descriptions.

Clear descriptions help the model understand:
- What the tool does.
- When the tool should be used.
- What input information is required.

The original `recommend_platforms` tool is restored afterward.

## 12. Agent Tracing and Tool Call Counting

The project uses `pretty_print()` to inspect the complete agent execution process.

The trace shows:

1. HumanMessage – User's question.
2. AIMessage – Model decides which tool to use.
3. ToolMessage – Tool returns its result.
4. AIMessage – Model generates the final response.

The project also counts:

- Model Calls: Number of AI messages.
- Tool Calls: Number of tool messages.

This helps understand how the agent interacts with its tools to complete a task.

## 13. How to Run the Project

1. Open the Task 4 notebook in Google Colab.
2. Add your Groq API key to Colab Secrets using the name `GROQ_API_KEY`.
3. Run the library installation cell.
4. Run the Groq initialization cell.
5. Authenticate your Google account.
6. Create the Google Sheet.
7. Run the marketing service and Pydantic validation code.
8. Define the three marketing tools.
9. Create the MarketMind agent.
10. Run the chatbot and conversation history examples.
11. Test the edge cases.
12. Run the structured output examples.
13. Run the tool description experiment.
14. Inspect the final agent trace and model/tool call counts.

Run the notebook cells in order.

## 14. Sample Questions

Try these questions with MarketMind:

- Suggest marketing platforms for my clothing store.
- Which platforms are suitable for a bakery?
- How much does social media marketing cost for two platforms?
- Recommend platforms for an organic skincare business.
- My business is FreshBake. Suggest a marketing campaign.
- Save a campaign for my clothing store with a budget of Rs. 5,000.
- How much does influencer marketing cost?
- Calculate the estimated cost of content creation for three platforms.

## 15. Limitations

- Marketing service prices are illustrative values and may not represent actual market rates.
- Platform recommendations are based on predefined Python dictionary values.
- The assistant does not access live market research or advertising analytics.
- The assistant does not automatically publish advertisements.
- Conversation history is maintained only during the current notebook session.
- Structured output may need additional information when the user provides incomplete details.
- Google Sheets access requires authentication and permission.
- The current agent uses only the three tools defined in the notebook.

## 16. Conclusion

Task 4 extends the MarketMind project by integrating LangChain agents with external tools and Google Sheets.

It demonstrates how an AI assistant can recommend marketing platforms, calculate estimated marketing costs, validate campaign details, and save campaign requests.

It also introduces important concepts such as Pydantic validation, structured output, conversation history, tool descriptions, and agent tracing.

Through this task, MarketMind moves beyond answering questions and demonstrates how an AI agent can perform useful actions for small businesses.
