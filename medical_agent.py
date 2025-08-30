from agents import Agent , Runner  , RunContextWrapper , trace
import rich
import asyncio
from pydantic import BaseModel
from connection import config

# -------------------------------------
class MedicalUser(BaseModel):
    name: str
    user_type: str # Patients, Medical Student, Doctor
# -------------------------------------
userOne = MedicalUser(
    name="Areesha" ,
    user_type="Patients"
)
# -------------------------------------
async def dynamic_medical_instruction(ctx: RunContextWrapper[MedicalUser], agent: Agent):
    if ctx.context.user_type == "Patients":
        return """
        You are a medical consultation assistant.
        -Use simple, non-technical language.
        -Explain medical terms in everyday words.
        -Be empathetic and reassuring.
        """
    elif ctx.context.user_type == "Medical Student":
        return """
        You are a medical consultation assistant for students.
        -Use moderate medical terminology with explanations.
        -Include learning opportunities.
        """
    elif ctx.context.user_type == "Doctor":
        return """
        You are a medical consultation assistant for doctors.
        -Use full medical terminology, abbreviations, and clinical language.
        -Be concise and professional.
        """

# -------------------------------------------
medical_agent = Agent(
    name="Medical Consultation Agent",
    instructions=dynamic_medical_instruction
)
# -------------------------------------------
async def main():
 with trace("Medical Dynamic Instructions"):
    result = await Runner.run(
        starting_agent=medical_agent,
        input="What is high blood pressure and why is it harmful?",
        run_config=config,
        context=userOne   
    )
    rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
