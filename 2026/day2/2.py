
with open("input.txt", "r") as f:
    code = f.read()

count = code.count("r") * 6
print(f"We start with a count of {count} due to {code.count("r")} r's.")

code = code.replace("r", "")
char = "r"
split = 5

if "v" in code:
    count += split
    count += code.count("v") * 6 - 6
    code = code.replace("v", "")
    split = 5
else:
    split -= 1

if "b" in code:
    count += split
    count += code.count("b") * 6 - 6
    code = code.replace("b", "")
    split = 5
else:
    split -= 1

if "g" in code:
    count += split
    count += code.count("g") * 6 - 6
    code = code.replace("g", "")
    split = 5
else:
    split -= 1

if "y" in code:
    count += split
    count += code.count("y") * 6 - 6
    code = code.replace("y", "")
    split = 5
else:
    split -= 1

if "o" in code:
    count += split
    count += code.count("o") * 6 - 6
    code = code.replace("o", "")

print(count)