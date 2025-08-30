from agents import Agent , Runner  , RunContextWrapper , trace
import rich
import asyncio
from pydantic import BaseModel
from connection import config

# -------------------------------------
class Passenger(BaseModel):
   name: str
   seat_preference: str    #window/aisle/middle/any
   travel_experience: str   #first_time/occasional/frequent/premium
# -------------------------------------------
passengerOne = Passenger(
   name="Areesha",
   seat_preference="middle",
   travel_experience="frequent"
)
# -------------------------------------------
async def airline_dynamic_instruction(ctx:RunContextWrapper[Passenger] , agent:Agent):
   rich.print("ctx:" , ctx)
   seat = ctx.context.seat_preference.lower()
   experience = ctx.context.travel_experience.lower()

   # window + first_time traveller
   if seat == "window" and experience == "first_time":
       return """
      You are a travel assistant for first-time window seat passengers.
      - Provide detailed information about the flight experience.
      - Offer tips for a comfortable journey.
      - Be patient and understanding.
      """

   # aisle + occasional traveller
   elif seat == "aisle" and experience == "occasional":
       return """
      You are a travel assistant for occasional aisle seat passengers.
      - Provide general information about the flight experience.
      - Offer tips for a comfortable journey.
      - Be patient and understanding.
      """

   # middle + frequent traveller
   elif seat == "middle" and experience == "frequent":
       return """
      You are a travel assistant for frequent middle seat passengers.
      - Provide general information about the flight experience.
      - Offer tips for a comfortable journey.
      - Be patient and understanding.
      """

   # any + premium traveller
   else:
       return """
      You are a travel assistant for premium passengers.
      - Provide personalized information about the flight experience.
      - Offer exclusive tips for a comfortable journey.
      - Be attentive and understanding.
      """

# -------------------------------------------


airline_agent = Agent(
    name="Airline Agent",
    instructions=airline_dynamic_instruction
)
# -------------------------------------------
async def main():
 with trace("Airline Agent - Dynamic Instructions"):
    result = await Runner.run(
        starting_agent=airline_agent,
        input="Can you give me tips and advice for my seat during the flight?",
        run_config=config,
        context=passengerOne
    )
    rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
