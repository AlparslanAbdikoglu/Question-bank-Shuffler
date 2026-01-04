import json
import random

# Define input and output file names
INPUT_FILENAME = 'questions.json'
OUTPUT_FILENAME = 'shuffled_questions.json'

def shuffle_answers(questions_list):
    """
    Iterates through the list of questions, shuffles the answers,
    and updates the correct index.
    """
    
    # Iterate through each question in the list
    for question in questions_list:
        print(f"Processing: Question #{question.get('number', '?')}")

        # Step 1: Save the correct answer text
        # Get the original answer list and the correct index
        original_answers = question['answers']
        original_correct_index = question['correct']
        
        # Find the correct answer text based on the index
        correct_answer_text = original_answers[original_correct_index]
        
        # Step 2: Shuffle the answer list
        # random.shuffle() shuffles the list in-place
        random.shuffle(original_answers)
        
        # Step 3: Find the new index of the correct answer
        # Use the .index() method to find the new position of the
        # previously saved answer text in the shuffled list.
        new_correct_index = original_answers.index(correct_answer_text)
        
        # Step 4: Update the 'correct' key in the dictionary
        # No need to update 'answers' separately as it was modified in-place
        question['correct'] = new_correct_index

    return questions_list

def main():
    """
    Main function that reads the JSON file,
    calls the shuffling function, and writes the result.
    """
    try:
        # Read the file (using UTF-8 encoding)
        with open(INPUT_FILENAME, 'r', encoding='utf-8') as f:
            questions_data = json.load(f)
        
        print(f"'{INPUT_FILENAME}' successfully loaded. {len(questions_data)} questions found.")
        
        # Shuffle the answers
        shuffled_data = shuffle_answers(questions_data)
        
        print("\nShuffling answers successful!")

        # Write the results to a new JSON file
        # indent=2 ensures pretty, readable formatting
        # ensure_ascii=False preserves accented and special characters
        with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as f:
            json.dump(shuffled_data, f, indent=2, ensure_ascii=False)
            
        print(f"Results successfully saved to '{OUTPUT_FILENAME}'.")

    except FileNotFoundError:
        print(f"ERROR: The file '{INPUT_FILENAME}' was not found.")
        print("Please ensure the file is in the script's directory.")
    except json.JSONDecodeError:
        print(f"ERROR: The file '{INPUT_FILENAME}' has an invalid JSON format.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the script if executed directly
if __name__ == "__main__":
    main()