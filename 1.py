with open("input.txt") as f:
    turns = [line.strip() for line in f if line.strip()]

dial = 50
count = 0

for i in turns:
    step = int(i[1:])
    if "L" in i:
        dial = (dial - step) % 100
    elif "R" in i:
        dial = (dial + step) % 100
    if dial == 0:
        count += 1

print(f"Part 1: {count}")

dial = 50
count = 0

for i in turns:
    step = int(i[1:])
    full_turns, rest = divmod(step, 100)
    count += full_turns

    if "L" in i:
        
        if dial > 0 and dial - rest <=0:
            count += 1
        dial = (dial - rest) % 100

    elif "R" in i:
        
        if dial + rest >=100:
            count += 1
        dial = (dial + rest) % 100

print(f"Part 2: {count}")