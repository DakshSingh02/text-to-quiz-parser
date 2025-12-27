# Text to Quiz Parser (Python)

This project converts raw text into simple quiz questions using rule-based logic.

## Why this project?
I wanted to understand how text can be transformed into structured quiz data before using AI models.
This helps in building reliable pipelines for AI-powered applications.

## Features
- Reads plain text input
- Extracts meaningful sentences
- Generates quiz questions in JSON format
- No external libraries required

## Tech Stack
- Python 3
- JSON

## Example Output
```json
{
  "question": "What is the main idea of ...?",
  "options": ["...", "...", "...", "..."],
  "correct_index": 0,
  "difficulty": "easy"
}
