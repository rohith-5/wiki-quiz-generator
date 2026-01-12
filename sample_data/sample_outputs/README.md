# Sample API Outputs

This directory will contain JSON responses from the API for different Wikipedia articles tested during development.

## Example Files to Generate:

1. `alan_turing_output.json` - Response for Alan Turing article
2. `world_war_ii_output.json` - Response for World War II article
3. `artificial_intelligence_output.json` - Response for AI article
4. `albert_einstein_output.json` - Response for Einstein article
5. `python_output.json` - Response for Python programming article

## How to Generate:

1. Run the backend server
2. Use the frontend to generate quizzes for each test URL
3. Save the API responses to JSON files in this directory
4. Or use curl/Postman to capture responses:

```bash
curl -X POST http://localhost:8000/api/generate-quiz \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Alan_Turing"}' \
  > alan_turing_output.json
```

These files serve as evidence of the system's functionality and quiz quality.
