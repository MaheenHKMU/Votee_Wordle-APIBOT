import requests # sends HTTP requests to the wordle
import random 
import sys # safely exit program during error 
from typing import List, Dict

BASE_URL = "https://wordle.votee.dev:8000"
# This base url is the wordle api provided in the email by Votee 

WORD_SIZE = 5 
MAX_ATTEMPTS = 6

def load_words(size: int) -> List[str]:
    """ 
    Basically it loads the words from the word.txt and returns only that match the required length 
    This allows the program to make valid guesses that API will accept
    """

    try:
        with open("words.txt", "r") as f:
            words = [w.strip().lower() for w in f if len(w.strip()) == size] 
            # strip is for the spaces and converting them to lowercase and filtering words by length
        
        if not words:
            raise ValueError("No words of correct length found")
        
        return words
    
    except FileNotFoundError:
        # This is to exit safely if words.txt file is not installed
        print("Error: words.txt file not found.")
        sys.exit(1)

def send_guess(word: str) -> List[Dict]:
    """
    Sends an guessed word to the /random API 
    So the API compares the guessed word against a randomly selected target word and returns feedback for each letter.
    """

    # Query parameter required by the API 
    params = {
        "guess" : word,
        "size": WORD_SIZE
    } 

    # Sending a get request to the /random
    response = requests.get(f"{BASE_URL}/random", params=params)

    # To check if the API responded correctly 
    if response.status_code != 200:
        print(f"API Error {response.status_code}: {response.text}")
        sys.exit(1)
    
    return response.json()

def is_correct(result: List[Dict]) -> bool:
    """
    Checks whether all the letters in the response 
    are marked as "correct".

    If true , the word has been guessed correctly 
    """
    return all(letter['result'] == "correct" for letter in result)

def print_feedback(result: List[Dict]) -> None:
    """
    Prints formatted feedback for each letter
    returned by the API 
    """
    for letter in result:
        slot = letter["slot"]
        char = letter["guess"]
        status = letter["result"]

        print(f" Slot{slot}: '{char}' -> {status}" )

def main():
    """
    Main Program Execution:
    - Loads words 
    - Randomly guesses the words 
    - Sends the guesses to the API
    - Stops when the words is guessed or attempts run out 
    """

    print("Starting Votee Wordle Bot")
    print(f"Word size: {WORD_SIZE}")
    print(f"Max attempts: {MAX_ATTEMPTS}")

    # Loads the words from the file with 5 letters 
    words = load_words(WORD_SIZE)

    # Track guesses to avoid repetition 
    used_guesses = set()

    for attempt in range(1, MAX_ATTEMPTS + 1):
        # selecting a random word that has not been used 
        guess = random.choice(words)
        while guess in used_guesses:
            guess = random.choice(words)

        used_guesses.add(guess)
        print(f"\nAttempt {attempt}: guessing '{guess}' ")

        result = send_guess(guess)
        print_feedback(result)

        # Stop early if the word is guessed 
        if is_correct(result):
            print("\n Word guessed successfully !! ")
            return 
        
    # In case if the max attempt is reached 
    print("\n Maximum attempts reached. GAME OVER.")

#Entry point for the program 

if __name__ == "__main__":
    main()