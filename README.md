# AI Structured JSON Output Validator

A small Python project that demonstrates how to make AI-generated data reliable by enforcing a schema, validating the output, and repairing invalid data.

## Project Goal

The goal of this project is to ensure that AI-generated data follows a predictable structure that Python code can safely use.

The project demonstrates:

- A defined output schema
- JSON/data validation
- Rejection of invalid output
- Automatic repair and retry
- Typed Python data
- A maximum retry limit

## How It Works

The program follows this flow:

AI Response
↓
Schema Validation
↓
Valid?
├── Yes → Return typed data
└── No → Repair response → Retry validation

## Schema

The project uses Pydantic to define a `StudentProfile` schema.

The required fields are:

| Field | Type | Description |
|---|---|---|
| name | string | Student name |
| age | integer | Student age |
| skills | list of strings | Student skills |
| student | boolean | Whether the person is a student |

The age must be between 13 and 100.

## Validation

Invalid data is rejected using Pydantic validation.

For example, the initial response contains values such as:

- `"17"` instead of an integer
- `"Python, AI"` instead of a list
- `"true"` instead of a boolean

The validator detects these type mismatches.

## Repair and Retry

When validation fails, the program enters a repair path.

The repair function converts common incorrect formats into the required types.

The program allows a maximum of 3 attempts.

If valid data is produced, it is returned as a typed `StudentProfile` object.

If all attempts fail, the program raises an error instead of returning unreliable data.

## Example Output

```json
{
  "name": "Alex",
  "age": 17,
  "skills": [
    "Python",
    "AI"
  ],
  "student": true
}
## Implementation Note

The current version uses a simulated AI response rather than an external AI API. This keeps the project self-contained and demonstrates the core structured-output workflow: schema validation, rejection of invalid data, repair, retry, and typed output.