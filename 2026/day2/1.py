
with open("input.txt", "r") as f:
    code = f.read()

count = 0

base = "roygbv" * len(code)
code = [c for c in code]

last_i = 0
char = code.pop(0)

for i, c in enumerate(base):
    if char == c:
        if i == 0:
            continue
        count += i - last_i
        if not code: break
        char = code.pop(0)
        last_i = i

print(count)
