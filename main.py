from file_assistant import FileAssistant

option = ""

assistant = FileAssistant()

print("==== Personal File Assistant ====")

def menu():
    print("1. Chat with File assistant ")
    print("2. Quit")


while option != "2":
    menu()
    option = input("Choose an option: ")
    if option == "1":
        assistant.chat()
    elif option == "2":
        print("bye")
