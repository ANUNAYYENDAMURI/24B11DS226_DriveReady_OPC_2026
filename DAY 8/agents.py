
import logging
from typing import Optional
from pydantic import BaseModel, Field

from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import llm, save_campaign


log = logging.getLogger("marketmind")


# --------------------------------------------------
# 1. Marketing Campaign Model
# --------------------------------------------------

class MarketingCampaign(BaseModel):

    business_name: Optional[str] = Field(
        default=None,
        description="Name of the business"
    )

    business_type: str = Field(
        description="Type of business, such as automobile showroom or restaurant"
    )

    product_service: Optional[str] = Field(
        default=None,
        description="Product or service being promoted"
    )

    budget: float = Field(
        description="Total marketing budget in rupees"
    )

    duration: str = Field(
        description="Marketing campaign duration"
    )

    target_audience: str = Field(
        description="Target customers"
    )

    platforms: list[str] = Field(
        description="Marketing platforms such as Instagram, Facebook and Google Ads"
    )

    campaign_goal: str = Field(
        description="Main marketing objective"
    )

    strategy: str = Field(
        description="Practical marketing strategy"
    )

    budget_allocation: dict[str, float] = Field(
        description="Budget allocated to each marketing platform"
    )

    content_ideas: list[str] = Field(
        description="Promotional content ideas"
    )


# --------------------------------------------------
# 2. Campaign Requirement Checker
# --------------------------------------------------

class CampaignCheck(BaseModel):

    complete: bool = Field(
        description="True only when business type, budget, duration, target audience, platforms and campaign goal are provided"
    )

    campaign: Optional[MarketingCampaign] = Field(
        default=None,
        description="Fill only when complete is true"
    )


# --------------------------------------------------
# 3. Marketing Consultant Agent
# --------------------------------------------------

SALES_PROMPT = """
You are MarketMind, a professional Marketing Consultant.

Your responsibility is to understand business requirements
and help business owners create digital marketing campaigns.

Instructions:

1. Understand the business type and products or services.
2. Identify the marketing budget and campaign duration.
3. Understand the target audience.
4. Identify suitable marketing platforms.
5. Understand the business marketing goal.
6. Suggest affordable and practical marketing strategies.
7. Never invent business information or statistics.
8. Do not guarantee marketing results.
9. If important information is missing, ask the business owner
   for the missing details.
10. When requirements are complete, explain that a campaign
    draft will be generated for owner approval.

Keep responses simple and professional.
"""

sales_agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SALES_PROMPT
)

checker = llm.with_structured_output(
    CampaignCheck,
    method="json_schema"
)


def sales(state: dict) -> dict:

    result = sales_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": state["message"]
            }
        ]
    })

    update = {
        "reply": result["messages"][-1].content,
        "done": state.get("done", []) + ["sales"]
    }

    try:

        check = checker.invoke(state["message"])

        if check and check.complete and check.campaign:

            campaign = check.campaign.model_dump()

            update["campaign"] = campaign

            log.info("sales: campaign requirements completed")

    except Exception as e:

        log.warning("sales checker fallback: %s", e)

    return update


# --------------------------------------------------
# 4. Marketing Content Creation Agent
# --------------------------------------------------

def marketing(state: dict) -> dict:

    campaign = state.get("campaign", {})

    post = llm.invoke(
        [
            (
                "system",
                "You are a professional digital marketing content creator "
                "for MarketMind. Write short, engaging promotional posts "
                "for social media. Keep the content under 40 words. "
                "Never invent prices, discounts, offers or statistics "
                "that the business owner did not provide."
            ),
            (
                "human",
                f"""
                Business requirements:
                {state["message"]}

                Campaign details:
                {campaign}

                Create an attractive promotional social media post.
                """
            )
        ]
    ).content

    log.info("marketing: promotional post generated")

    return {
        "post": post,
        "reply": "Draft promotional post for your review:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


# --------------------------------------------------
# 5. Business Owner Approval
# --------------------------------------------------

def owner_approval(state: dict) -> dict:

    decision = interrupt(
        {
            "question": "Does the business owner approve this marketing campaign?",
            "campaign": state["campaign"],
            "post": state.get("post", "")
        }
    )

    approved = str(decision).strip().lower() in ("yes", "y")

    log.info("owner_approval: approved=%s", approved)

    return {
        "approved": approved
    }


# --------------------------------------------------
# 6. Campaign Operations
# --------------------------------------------------

def operations(state: dict) -> dict:

    campaign = state["campaign"]

    save_campaign(campaign)

    invoice = (
        f"MARKETMIND CAMPAIGN REPORT\n"
        f"Business: {campaign['business_name'] or campaign['business_type']}\n"
        f"Campaign: {campaign['campaign_goal']}\n"
        f"Duration: {campaign['duration']}\n"
        f"Total Budget: Rs {campaign['budget']}\n"
        f"Platforms: {', '.join(campaign['platforms'])}\n"
        f"Status: Approved"
    )

    log.info(
        "operations: campaign saved with budget Rs %s",
        campaign["budget"]
    )

    return {
        "invoice": invoice,
        "reply": (
            "Your marketing campaign has been approved and saved!\n\n"
            + invoice
        ),
        "done": state.get("done", []) + ["operations"]
    }


# --------------------------------------------------
# 7. Campaign Rejection
# --------------------------------------------------

def decline(state: dict) -> dict:

    log.info("decline: business owner rejected campaign")

    return {
        "reply": (
            "Your marketing campaign was rejected. "
            "No campaign data was saved. "
            "You can provide updated requirements to generate a new campaign."
        )
    }
