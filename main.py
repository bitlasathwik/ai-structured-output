import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError


# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# Schema
class StudentProfile(BaseModel):
    name: str
    age: int = Field(ge=13, le=100)
    skills: list[str]
    student: bool


def generate_profile(user_input: str, max_retries: int = 3) -> StudentProfile:
    prompt = f"""
Create a student profile from the following information:

{user_input}

Return data that matches the required StudentProfile schema.
"""


    for attempt in range(1, max_retries + 1):
        try:
            response = client.responses.parse(
                model="gpt-4o-mini",
                input=prompt,
                text_format=StudentProfile,
            )

            profile = response.output_parsed

            if profile is None:
                raise ValueError("Model did not return structured data.")

            return profile

        except (ValidationError, ValueError) as error:
            print(f"Attempt {attempt} failed: {error}")

            if attempt == max_retries:
                raise RuntimeError(
                    "Failed to generate valid structured data "
                    f"after {max_retries} attempts."
                ) from error


def main():
    user_input = input(
        "Enter student information "
        "(example: Alex is 17 and knows Python and AI): "
    )

    profile = generate_profile(user_input)

    print("\nValid structured output:")
    print(profile.model_dump_json(indent=2))


if __name__ == "__main__":
    main() 