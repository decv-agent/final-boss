import os

NAME = "The Gravecradle"

assert 1 <= len(NAME) <= 60 and NAME.strip()
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(NAME)
