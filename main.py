import json

def generate_questions(text, n=5):
    sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 20]
    questions = []

    for i, sentence in enumerate(sentences[:n]):
        question = {
            "question": f"What is the main idea of: '{sentence[:40]}...?'",
            "options": [
                sentence,
                "Not related",
                "Opposite meaning",
                "Irrelevant information"
            ],
            "correct_index": 0,
            "difficulty": "easy"
        }
        questions.append(question)

    return questions


if __name__ == "__main__":
    with open("sample_input.txt", "r", encoding="utf-8") as f:
        text = f.read()

    quiz = generate_questions(text)

    print(json.dumps({"questions": quiz}, indent=2))
