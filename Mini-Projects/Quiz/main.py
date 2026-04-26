'''
KANYE QUIZ
'''

from rich.console import Console
from rich.table import Table

console = Console()
table = Table(title = "Hello")

inp = ""

tries = 0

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
        console.print(questions[i], style = "blue")
        console.print(answers[i], style = "bold cyan")
        console.print("--------------------------------------", style = "white")
        inp = console.input("[bold white]Enter: ")
        print("\n")
        if inp.lower() == correct_answers[i]:
            tries += 1
            if correct_answers[i] == "b":
                console.print("Tries: ", tries, "/ 6", style = "bold green")


def main():
    inp()

#Call every function
main()