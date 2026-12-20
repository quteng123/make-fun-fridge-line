import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("You open me at 2 AM like I hide answers; I only have leftovers and judgment.\n")
