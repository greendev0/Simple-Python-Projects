from rich.console import Console
from rich.table import Table
console = Console()
table = Table(title = "Result")

inp_array = []
array = []
inp = ""


def user_input():
    #welcoming text
    console.print("Welcome to [cyan]Auto sort[/]. In here, [bold white]you will enter a list of numbers, then pick what type of sort you want to use, and with it, the sorter will sort your list from the smallest to the biggest number while showing the whole process of it.[/]\n")

    global inp
    inp = console.input("[white]Enter: ")

def put_numbers_to_an_array():
    global inp
    imp = ""
    count = 0
    int_number = 0
    
    for number in inp:
        if number != " ":
            int_number = str(number)
            imp += str(number)
        else:
            inp_array.append(imp)
            imp = ""

#     66 32 89 2 
"""
BUBLE SORT
"""
def bubble_sort():    
    for num in range(len(inp_array)):
        for second_num in range(len(inp_array) - 1):
            if inp_array[second_num + 0] > inp_array[second_num + 1]:
                a = inp_array[second_num]
                a = str(a)
                inp_array[second_num] = inp_array[second_num + 1]
                inp_array[second_num + 1] = a
                a = 0
                table.add_row(str(inp_array))
                console.print(table, style = "bold white")

'''
INSERTION SORT
'''
def insertion_sort():
    global inp_array

    #Turn the array values to int
    for i in range(len(inp_array)):
        inp_array[i] = int(inp_array[i])

    for j in range(len(inp_array)):
        for i in range(len(inp_array) - 1):
            if inp_array[i + 1] < inp_array[i + 0]:
                a = inp_array[i]
                inp_array[i] = inp_array[i + 1]
                inp_array[i + 1] = a
                a = 0
                table.add_row(str(inp_array))
                console.print(table, style = "bold white")
                if i > len(inp_array) - 1:
                    i = 0


'''
PICK A SORTER
'''
def pick_sorter():
    uinput = ""
    print("What sorter would you like to use ?  (typing 'help' will show every available sorter) ")

    inpu = input()

    if inpu == "help":
        print('type "bubble" for the bubble sort')
        print('type "insertion" for the insertion sort')
        uinput = input("Enter: ")
        if uinput.lower() == "bubble":
            print("Bubble sort: ")
            bubble_sort()
        elif uinput.lower() == "insertion":
            print("Insertion sort: ")
            insertion_sort()

    elif inpu.lower() == "bubble":
        print("Bubble sort: ")
        bubble_sort()
    elif inpu.lower() == "insertion":
        print("Insertion sort: ")
        insertion_sort()
    


def main():
    user_input()
    put_numbers_to_an_array()
    pick_sorter()

# Call every function
main()
