# Votee Wordle Bot 

# Overview 
This project is a simple Python program that interacts with the Votee AI's Wordle like API.
The program automatically sends random word guesses to the API and displays feedback 
for each guessed letter.

This solution is intentionally kept simple to demonstrate:
- Correct API usage
- Clean and readable Python code 
- Proper Control flow and error handling 
- Clear Documentation 

Rather than implementing an optimal Wordle-solving strategy, the focus is on clarity, correctness, and maintainability, which aligns 
with the the requirement of the task.

-------------------------------------------------------------------------------------------------------------------------------------

## API Usage 
The program uses the **/random** endpoint provided by the Votee's Wordle API.

The base URL alone ("https://wordle.votee.dev:8000") does not return content.
Actual API calls are made by appending specific endpoints such as '/random'

used in this project:

The API return feedback for each letter in the guessed word:
- "absent" -> letter not in the word
- "present" -> letter in the word but wrong position 
- "correct" -> letter in the correct position 

-------------------------------------------------------------------------------------------------------------------------------------

# How the Program works
1. Loads a list of valid words from the "words.txt"
2. Randomly selects a word of the correct length 
3. Sends the guessed word to the '/random' API endpoint 
4. Receives and prints feedback for each letter 
5. Repeats until:
    - the word is guessed correctly, or 
    - the maximum number of attempts is reached 

The guessing strategy is intentionally random, as specified by the task description 

---------------------------------------------------------------------------------------------------------------------------------------
## Project Structure 

votee_wordle/
---> main.py  #Main application logic
---> words.txt #List of valid words used for guessing  
---> requirements.txt #Project dependencies
---> README.md #Project Description 

### Python Dependencies 
The only external dependencies used is:
= 'requests' - for making HTTP requests to the API 

All other modules used ('random', 'sys', 'typing') are part of the Python's Library.

### Install the Required dependencies using 
pip install -r requirements.txt