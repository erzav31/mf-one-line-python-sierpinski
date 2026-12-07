import os

# One line, one trick: x & y == 0 marks exactly the Sierpinski gasket.
ENTRY = "print('\\n'.join(''.join('*'if x&y==0 else' 'for x in range(32))for y in range(32)))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
