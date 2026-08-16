from pydantic import BaseModel, Field, ValidationError


# Schema: defines exactly what valid output must contain
class StudentProfile(BaseModel):
    name: str
    age: int = Field(ge=13, le=100)
    skills: list[str]
    student: bool


# Simulated AI response.
# This response intentionally contains invalid types.
AI_RESPONSE = {
    "name": "Alex",
    "age": "17",
    "skills": "Python, AI",
    "student": "true"
}


def repair_response(data: dict) -> dict:
    """
    Repair common formatting/type problems in the AI response.
    In a real AI application, this could instead send the
    validation error back to the model and request corrected JSON.
    """

    repaired = data.copy()

    # Convert age from string to integer
    if isinstance(repaired.get("age"), str):
        repaired["age"] = int(repaired["age"])

    # Convert comma-separated skills into a list
    if isinstance(repaired.get("skills"), str):
        repaired["skills"] = [
            skill.strip()
            for skill in repaired["skills"].split(",")
        ]

    # Convert string boolean to actual boolean
    if isinstance(repaired.get("student"), str):
        repaired["student"] = repaired["student"].lower() == "true"

    return repaired


def get_valid_profile(data: dict, max_retries: int = 3) -> StudentProfile:

    current_data = data

    for attempt in range(1, max_retries + 1):

        try:
            profile = StudentProfile.model_validate(current_data)

            print(f"Attempt {attempt}: VALID")
            return profile

        except ValidationError as error:

            print(f"Attempt {attempt}: INVALID")
            print("Validation failed.")

            if attempt == max_retries:
                raise RuntimeError(
                    "Could not produce valid structured data."
                ) from error

            print("Attempting repair...")
            current_data = repair_response(current_data)

    raise RuntimeError("Unexpected validation failure.")


def main():

    profile = get_valid_profile(AI_RESPONSE)

    print("\nFinal valid typed data:")
    print(profile.model_dump_json(indent=2))


if __name__ == "__main__":
    main()