#---
import random
import os
from pathlib import Path
from rich.console import Console
#---

words = ""
choice = ""

console = Console()

tries = 0

playing = True

#Read the file containing the words
def read_file():
    global words
    file_path = Path(__file__).parent / "words.txt"
    with file_path.open('r', encoding = 'utf-8') as file:
        return [line.strip() for line in file if len(line.strip()) == 5]

#Choose a random word from the file
def choose_word():
    global choice
    global words
    words = read_file()
    choice = random.choice(words)

    return choice

# Littearly everything
def word_guessing():
    ##
    global playing
    global tries
    correct_letters = []
    remaining_letters = []
    letters = []
    count = 0
    fcount = 0
    safety = 0
    choice = choose_word()
    ##

    console.print("-----HOMEMADE WORLDE-----", style = "bold cyan")
    #While loop
    while playing:
        inp = console.input("[bold white]Enter: ")
        tries += 1
        
        #Add correct letters to an array
        for j in inp.lower():
            
            safety = choice[fcount]
            remaining_letters.append(safety)               #The yellow letters thingy
            fcount += 1                                    #Count how many tries it took
            
            if  safety == j:                               #Check if user typed the correct letter
                correct_letters.append(safety)             #If yes, append the letter of the word to an array
            
            else:
                correct_letters.append("_")                #If not, append "_"

            if j in remaining_letters and not j in correct_letters:
                letters.append(j)                          #If one of the user's letters are in the wrong place, but are in the word, then append it to a different array

        fcount = 0
        i = 0
        #Print the correct letters
        for i in correct_letters:
            if len(correct_letters) == 5:
                console.print(*correct_letters, style = "bold green") #Print letters that are in the array of correct_letters
            if i in correct_letters:
                correct_letters.remove(i)                             #Print letters that were in the wrong place
        correct_letters = [] #Reset array

        for letter in letters:
            if letter in correct_letters:
                letters.remove(letter)                                #DEBUG: Don't print letters from letters[] if they are in the correct_letters[].
            else:
                if not letters == []:
                    console.print(*letters, " are in the wrong place", style = "bold red")
                    letters = []
            

        #quit
        if inp.lower() == "quit":
            playing = False
            inp = input("Replay (r)") #guit game, but have the chance to replay it
        #replay
        if not playing and inp == "r":
            playing = True
            word_guessing()           #If user chose to reset and play again, play again
            
        
        if inp.lower() == choice:
            print("You won!        It took you only ", tries, " tries!") #Win text
            print("-------------------------------------------")
            playing = False

#Call the function
word_guessing()
