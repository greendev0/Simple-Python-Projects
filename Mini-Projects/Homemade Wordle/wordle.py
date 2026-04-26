import random
import os
from pathlib import Path
from rich.console import Console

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
            #The yellow letters thingy
            remaining_letters.append(safety)
            ###
            fcount += 1
            
            if  safety == j:
                correct_letters.append(safety)
            
            else:
                correct_letters.append("_")

            if j in remaining_letters:
                letters.append(j)

        fcount = 0
        i = 0
        #Print the correct letters
        for i in correct_letters:
            if len(correct_letters) == 5:
                console.print(*correct_letters, style = "bold green")
            if i in correct_letters:
                correct_letters.remove(i)
        correct_letters = []

        for letter in letters:
            if letter in correct_letters:
                letters.remove(letter)
            else:
                for i in letters:
                    if i not in correct_letters:
                        if not letters == []:
                            console.print(*letters, " are in the wrong place", style = "bold red")
                            letters = []
            

        #quit
        if inp.lower() == "quit":
            playing = False
            inp = input("Replay (r)")
        #replay
        if not playing and inp == "r":
            playing = True
            word_guessing()
            
        
        if inp.lower() == choice:
            print("You won!        It took you only ", tries, " tries!")
            print("-------------------------------------------")
            playing = False

word_guessing()
