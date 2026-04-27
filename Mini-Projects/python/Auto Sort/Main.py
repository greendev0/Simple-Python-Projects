#---
from rich.console import Console
from rich.table import Table
console = Console()
table = Table(title = "Result")
#---

inp_array = []
inp = ""


def user_input():
    #welcoming text
    console.print("Welcome to [cyan]Auto sort[/]. In here, [bold white]you will enter a list of numbers, then pick what type of sort you want to use, and with it, the sorter will sort your list from the smallest to the biggest number while showing the whole process of it.[/]\n")

    global inp
    inp = console.input("[white]Enter: ") #"Enter: " at the start of the program

def put_numbers_to_an_array():
    global inp
    append_var = ""
    count = 0
    int_number = 0
    
    for number in inp:
        if number != " ":                  #Slice if the "number" is a space bar
            int_number = str(number)       #Turn the number to a string
            append_var += str(number)      #Add the number to the variable for appending
        else:
            inp_array.append(append_var)   #Append the number to an array
            append_var = ""                #reset the variable for appending


"""
BUBLE SORT
"""
def bubble_sort():    
    for num in range(len(inp_array)):
        for second_num in range(len(inp_array) - 1):
            if inp_array[second_num + 0] > inp_array[second_num + 1]:  #If the first number is smaller than the neighbouring number:
                a = inp_array[second_num]                              #Store the number as a variable
                a = str(a)                                             #Turn the variable to a string
                inp_array[second_num] = inp_array[second_num + 1]      #Switch the first number's position to second number's position
                inp_array[second_num + 1] = a                          #Switch the second number's position to first number's position
                a = 0                                                  #Reset the variable (idk if this is neccessary
                table.add_row(str(inp_array))                          #Fancy table print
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
            if inp_array[i + 1] < inp_array[i + 0]:                   #If the second number of the array is bigger than the first number:
                a = inp_array[i]                                      #Store the first number as a variable  
                inp_array[i] = inp_array[i + 1]                       #Switch the first number's position to the second number's position
                inp_array[i + 1] = a                                  #Switch the second number's position to the first number's position
                a = 0                                                 #Reset the variable
                table.add_row(str(inp_array))                         #Fancy table print
                console.print(table, style = "bold white")
                if i > len(inp_array) - 1:    #Prolly not neccessary
                    i = 0


'''
PICK A SORTER
'''
def pick_sorter():
    uinput = ""
    print("What sorter would you like to use ?  (typing 'help' will show every available sorter) ")

    inpu = input()

    #Simple if elif statements for better experience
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
