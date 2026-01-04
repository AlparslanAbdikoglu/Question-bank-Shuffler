# Question Randomizer

This Python script is designed to shuffle answers within a JSON-based question set for game show. It ensures that while the answers are randomized, the pointer to the correct answer is updated accordingly.

## Features
- Reads questions from a `questions.json` file.
- Shuffles the order of answers for each question.
- Updates the `correct` index to match the new position of the correct answer.
- Saves the results to a new `shuffled_questions.json` file.
- Preserves UTF-8 characters

## Prerequisites
- Python 3.x installed.

## Usage
1.  Ensure you have a file named `questions.json` in the same directory as the script. The JSON structure should follow this format:
    ```json
    [
      {
        "number": 1,
        "question": "What is the capital of France?",
        "answers": ["Paris", "London", "Berlin", "Madrid"],
        "correct": 0
      }
    ]
    ```
2.  Run the script using the following command:
    ```bash
    python3 randomizer.py
    ```
3.  The shuffled questions will be saved to `shuffled_questions.json`.

## File Structure
- `randomizer.py`: The main script logic.
- `questions.json`: Your input question set.
- `shuffled_questions.json`: The generated output file.

## License
MIT
