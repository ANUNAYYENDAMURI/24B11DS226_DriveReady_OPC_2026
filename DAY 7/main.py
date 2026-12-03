
import uuid
import json
from langgraph.types import Command
from graph import graph

while True:
    msg = input("\nBusiness Owner (or 'quit'): ").strip()

    if msg.lower() == "quit":
        break

    # One thread per marketing campaign
    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    try:
        # Send business requirements to MarketMind
        result = graph.invoke({"message": msg}, config)

        # Check whether human approval is required
        if "__interrupt__" in result:

            campaign_data = result["__interrupt__"][0].value

            campaign = campaign_data.get("campaign", campaign_data)

            print("\n========== MARKETMIND CAMPAIGN ==========")
            print(json.dumps(campaign, indent=4, ensure_ascii=False))

            # Ask business owner for approval
            answer = input(
                "\nBusiness Owner, approve this marketing campaign? (yes/no): "
            ).strip().lower()

            while answer not in ["yes", "no"]:
                answer = input("Please enter yes or no: ").strip().lower()

            # Resume LangGraph after human decision
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nMarketMind:", result.get("reply", "Campaign processing completed."))

    except Exception as e:
        print(
            "\nMarketMind: Sorry, I couldn't process your marketing request."
        )
        print("Please provide your business type, target audience and budget.")
        print("(Error:", e, ")")
