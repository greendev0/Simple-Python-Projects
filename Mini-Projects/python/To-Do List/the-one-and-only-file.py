#---
from rich.console import Console
from rich.table import Table
#---

inp = ""
console = Console()

def welcome():
    console.print("[bold white]===TO-DO LIST==")
    console.print("[bold]Controls[/]: enter [bold green]'that's it'[/] when you're done with the tasks!")

def tasks():
    global inp
    active = True
    done = False
    number = []
    to_do_list = "[bold white]===TO-DO LIST===[/]\n"
    array = []
    
    for i in range(100): #This does make the maximum of tasks only 100, but WHO even needs that many tasks
        if active:
            inp = console.input(f"{int(i) + 1}. ")                  #Print something like: "1. "    
            to_do_list += f"{i + 1}. {inp}\n"
            number.append(str(i))
            if inp != "thats it" or inp != "that's it":             #If the input isn't "that's it" then store the input to an array
                array.append(f"{i + 1}. {inp}\n")        
        if inp.lower() == "that's it" or inp.lower() == "thats it": #If it is "that's it":
            active = False
            done = True
            console.print("So, you're done with the tasks. Now, [bold]to mark them as finished type the number before the task.\n[/]") #Text
            inp = console.input("[bold white]Enter: ")              #Input
            if inp in number:                                       #If the input is a number from the array:
                while done:
                    to_do_list = to_do_list.replace(array[int(inp) - 1], "") #Remove the task from the array
                    console.print(to_do_list)                                #Print the newely updated array
                    inp = console.input("[white]Enter: ")                    #Input
                    print("\n")
                

def main():
    welcome()
    tasks()

#call every function
main()
