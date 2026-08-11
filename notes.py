def save_note():

    note = input("write your note: ")

    file = open("notes.txt", 'a')

    file.write(note + "\n")

    file.close()

    print("Note saved!")