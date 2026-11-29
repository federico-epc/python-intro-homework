try:
    with open('../data/missing.txt', 'r') as file:
        content = file.read()
except FileNotFoundError:
    print("File not found!")
