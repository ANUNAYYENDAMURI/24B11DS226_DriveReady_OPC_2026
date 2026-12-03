
import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # Read GROQ_API_KEY from .env

# Groq LLM Configuration
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)


# Save approved marketing campaign
def save_campaign(
    campaign: dict,
    path: str = "data/campaigns.csv"
) -> None:

    """Save approved marketing campaign details into CSV."""

    os.makedirs("data", exist_ok=True)

    is_new = not os.path.exists(path)

    # CSV column names
    fieldnames = [
        "business_name",
        "business_type",
        "product_service",
        "budget",
        "duration",
        "target_audience",
        "platforms",
        "campaign_goal",
        "strategy",
        "budget_allocation",
        "content_ideas"
    ]

    with open(path, "a", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames
        )

        if is_new:
            writer.writeheader()

        # Convert lists and dictionaries into CSV-friendly strings
        row = campaign.copy()

        row["platforms"] = ", ".join(row["platforms"])
        row["budget_allocation"] = str(row["budget_allocation"])
        row["content_ideas"] = " | ".join(row["content_ideas"])

        writer.writerow(row)

    print("Marketing campaign saved successfully!")
