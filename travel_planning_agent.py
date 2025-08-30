from agents import Agent, Runner, RunContextWrapper, trace
import rich
import asyncio
from pydantic import BaseModel
from connection import config

# -------------------------------------
class Traveler(BaseModel):
    trip_type: str          # adventure / cultural / business
    traveler_profile: str   # solo / family / executive / medical_student / doctor

# -------------------------------------------
travelerOne = Traveler(
    trip_type="adventure",
    traveler_profile="solo"
)

# -------------------------------------------
async def travel_dynamic_instruction(ctx: RunContextWrapper[Traveler], agent: Agent):
    trip = ctx.context.trip_type.lower()
    profile = ctx.context.traveler_profile.lower()

    # Adventure + Solo
    if trip == "adventure" and profile == "solo":
        return """
        You are a travel planner for a solo adventure traveler.
        - Suggest exciting outdoor activities and adventures.
        - Provide safety tips for traveling alone.
        - Recommend social hostels or group tours for meeting new people.
        """

    # Cultural + Family
    elif trip == "cultural" and profile == "family":
        return """
        You are a travel planner for a cultural family trip.
        - Focus on educational attractions and historical landmarks.
        - Recommend kid-friendly museums and interactive experiences.
        - Suggest family-friendly accommodations and restaurants.
        """

    # Business + Executive
    elif trip == "business" and profile == "executive":
        return """
        You are a travel planner for a business executive traveler.
        - Emphasize efficiency and convenience.
        - Suggest hotels near airports with reliable WiFi and business centers.
        - Recommend premium lounges and time-saving transport options.
        """

    # Medical Student / Doctor (any trip)
    else:
        return """
        You are a travel planner for a medical traveler.
        - Suggest destinations with good healthcare facilities.
        - Recommend quiet study/work-friendly environments.
        - Provide options for stress relief and relaxation.
        """

# -------------------------------------------
travel_agent = Agent(
    name="Travel Agent",
    instructions=travel_dynamic_instruction
)

# -------------------------------------------
async def main():
    with trace("Travel Agent - Dynamic Instructions"):
        result = await Runner.run(
            starting_agent=travel_agent,
            input="Can you suggest a good plan for my trip?",
            run_config=config,
            context=travelerOne
        )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
