'''
KANYE QUIZ
'''

#---
from rich.console import Console
from rich.table import Table
#---

console = Console()
table = Table(title = "Hello")

inp = ""

tries = 0
correct_answers = 0

questions = [
    "How many kids does Kanye have ?",
    "What year was Donda released ?",
    "Which one of the songs are in 'My beautiful , Dark, Twisted Fantasy' ?",
    "How old is Kanye ?",
    "Is he a robot ?",
    "Which one of these albums dropped in 2026 ?"
]

answers = [
    "A) 2  B) 3  C) 4",
    "A) 2020  B) 2018  C) 2021",
    "A) So Appalled  B) Twisted  C) In America",
    "A) 40  B) 49  C) 48",
    "A) Yes  B) No",
    "A) Kids See Ghosts  B) BULLY  C) ye"
]

correct_answers = [
    "c",
    "c",
    "a",
    "c",
    "a",
    "b"
]

def inp():
    global tries
    for i in range(len(questions)):
        console.print(questions[i], style = "blue")                              #Print the questions as blue
        console.print(answers[i], style = "bold cyan")                           #Print the answers as cyan
        console.print("--------------------------------------", style = "white") #Decoration
        inp = console.input("[bold white]Enter: ")                               #Input
        print("\n")
        tries += 1 
        if inp.lower() == correct_answers[i]:                                    #If the answer is correct:                                             
            correct_answers += 1                                                 #Add a point
            if correct_answers[i] == "b":                                        #In this case, we only have the answer "b" once, and it's at the end. So I made the program check if it has arrived to that answer, and if yes game over... Not the best way to end a game, but yeah. Works.
                console.print("Tries: ", tries, "/ 6", style = "bold green")     #Game over


def main():
    inp()

#Call every function
main()
