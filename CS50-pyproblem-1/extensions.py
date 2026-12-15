def clear():
    print("\033c", end="")

clear()
file_formats = [".jpg", ".jpeg", ".gif", ".png", ".pdf", ".txt", ".zip"]
input_file = input("Filename: ")

if input_file.lower().endswith(tuple(file_formats)):
    extension = input_file.split(".")[-1]
    print(f"\nimage/{extension}\n")
else:
    print("\napplication/octet-stream\n")