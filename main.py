import os

ENTRY = "Sorry, I quit: after 9 winters holding you dry with one bent rib, I took the bus home and left you standing in my weather."
CAP = 280

assert ENTRY.isascii() and 1 <= len(ENTRY.encode()) <= CAP
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(ENTRY)
print(len(ENTRY.encode()))
