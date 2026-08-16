from pydantic import BaseModel, Field, ValidationError


# 1. Define the required schema
class StudentProfile(BaseModel):
    name: str
    age: int = Field(ge=13, le=100)
    skills: list[str]
    student: bool


# 2. Simulated AI responses
# The first response is intentionally invalid.
AI_RESPONSES = [
    {
        "name": "Alex",
        "age": "seventeen",
        "skills": "Python and AI",
        "student": "yes"
    },
    {
        "name": "Alex",
        "age": 17,
        "skills": ["Python", "AI"],
        "student": True
    }
]


# 3. Validate the response and retry if it fails
def get_valid_profile(max_retries=3):
    for attempt in range(max_retries):
        try:
            data = AI_RESPONSES[attempt]

            profile = StudentProfile.model_validate(data)

            print(f"Attempt {attempt + 1}: VALID")
            return profile

        except (ValidationError, IndexError) as error:
            print(f"Attempt {attempt + 1}: INVALID")
            print("Validation error:", error)

    raise RuntimeError("Could not produce valid structured data.")


# 4. Run the program
def main():
    profile = get_valid_profile()

    print("\nFinal valid typed data:")
    print(profile.model_dump_json(indent=2))


if __name__ == "__main__":
    main()