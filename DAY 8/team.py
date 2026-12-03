
import logging
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)

log = logging.getLogger("team")


# Shared state for MarketMind agents
class TeamState(TypedDict, total=False):
    message: str
    reply: str
    campaign: dict
    approved: bool
    post: str
    done: list
    next: str


# Supervisor decision format
class Decision(BaseModel):
    next: Literal["marketing", "sales", "operations", "FINISH"]
    reason: str = Field(description="One short reason")


SUPERVISOR_PROMPT = """
You manage the MarketMind AI Marketing Strategy team.

Choose which agent should work next:

- sales: Extract business requirements from the owner's message.
- marketing: Generate a marketing strategy and promotional content.
- operations: Send the campaign for owner approval.
- FINISH: The campaign has been processed.

Workflow:
1. Sales extracts the business requirements.
2. Marketing creates the campaign strategy and promotional post.
3. Operations waits for the owner's approval.
4. If approved, save the campaign.
5. If rejected, stop the workflow.

Each agent should act only once per request.
"""

# Track completed agents
def add_done(state: TeamState, name: str, result: dict) -> dict:
    done = list(state.get("done", []))

    if name not in done:
        done.append(name)

    return {
        **result,
        "done": done
    }


# Agent wrappers ensure completed agents are recorded
def run_sales(state: TeamState) -> dict:
    log.info("Sales Agent started")
    result = sales(state)
    log.info("Sales Agent completed")
    return add_done(state, "sales", result)


def run_marketing(state: TeamState) -> dict:
    log.info("Marketing Agent started")
    result = marketing(state)
    log.info("Marketing Agent completed")
    return add_done(state, "marketing", result)


def run_operations(state: TeamState) -> dict:
    log.info("Operations Agent started")
    result = operations(state)
    log.info("Operations Agent completed")
    return add_done(state, "operations", result)


def run_decline(state: TeamState) -> dict:
    log.info("Campaign rejected by business owner")
    result = decline(state)
    return add_done(state, "decline", result)


# Supervisor
def supervisor(state: TeamState) -> dict:

    done = state.get("done", [])

    if "operations" in done or "decline" in done:
        nxt, why = "FINISH", "campaign workflow completed"

    elif "marketing" in done:
        nxt, why = "operations", "campaign ready for owner approval"

    elif "sales" in done:
        nxt, why = "marketing", "business requirements extracted"

    else:
        nxt, why = "sales", "new business request received"

    log.info("supervisor -> %s (%s)", nxt, why)

    return {"next": nxt}


# Routing function
def route(state: TeamState) -> str:
    return state["next"]


# Check owner approval
def after_approval(state: TeamState) -> str:
    if state.get("approved") is True:
        return "operations"

    return "decline"


# Build LangGraph
builder = StateGraph(TeamState)

builder.add_node("supervisor", supervisor)
builder.add_node("sales", run_sales)
builder.add_node("marketing", run_marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", run_operations)
builder.add_node("decline", run_decline)


# Starting point
builder.add_edge(START, "supervisor")


# Supervisor routing
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "operations": "owner_approval",
        "FINISH": END
    }
)


# Owner approval routing
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)


# Return to supervisor after agent execution
for name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(name, "supervisor")


# Compile graph with memory checkpointing
graph = builder.compile(
    checkpointer=InMemorySaver()
)

log.info("MarketMind multi-agent graph compiled successfully")
