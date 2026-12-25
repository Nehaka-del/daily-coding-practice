def is_balanced(expression: str) -> bool:
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in expression:
        if char in "([{":
            stack.append(char)

        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return not stack


if __name__ == "__main__":
    expression = input("Enter an expression: ")

    if is_balanced(expression):
        print("Balanced brackets")
    else:
        print("Unbalanced brackets")