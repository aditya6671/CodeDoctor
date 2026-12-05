from ai import debug_code

language = input("Enter programming language: ")

print("\nPaste your code below.")
print("When finished, type END on a new line.\n")

lines = []

while True:
    line = input()
    if line == "END":
        break
    lines.append(line)

code = "\n".join(lines)

result = debug_code(language, code)

print("\n========== CODE DOCTOR ==========")
print(result)