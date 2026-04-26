from rich.console import Console
from rich.table import Table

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
    
    for i in range(100):
        if active:
            inp = console.input(f"{int(i) + 1}. ")
            to_do_list += f"{int(i) + 1}. {inp}\n"
            number.append(str(i))
            if inp != "thats it" or inp != "that's it":
                array.append(f"{i + 1}. {inp}")
        if inp.lower() == "that's it" or inp.lower() == "thats it":
            active = False
            done = True
            console.print("So, you're done with the tasks. Now, [bold]to mark them as finished type the number before the task.\n[/]")
            inp = input("[bold white]Enter: ")
            if inp in number:
                while done:
                    to_do_list = to_do_list.replace(array[int(inp) - 1], "")
                    console.print(to_do_list)
                    inp = console.input("[white]Enter: ")
                    print("\n")
                

def main():
    welcome()
    tasks()

#call every function
main()
