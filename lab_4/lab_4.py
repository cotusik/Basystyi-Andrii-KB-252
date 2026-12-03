priority = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}


def to_rpn(expr):
    for s in "+-*/^()":
        expr = expr.replace(s, " " + s + " ")
    tokens = expr.split()

    out = []
    stack = []

    for token in tokens:
        if token == "(":
            stack.append(token)
        elif token == ")":
            while stack[-1] != "(":
                out.append(stack.pop())
            stack.pop()
        elif token in priority:
            while len(stack) > 0 and stack[-1] != "(" and priority[stack[-1]] >= priority[token]:
                out.append(stack.pop())
            stack.append(token)
        else:
            out.append(token)

    while len(stack) > 0:
        out.append(stack.pop())

    return out


def calc_rpn(rpn):
    stack = []

    for token in rpn:
        if token in priority:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(a / b)
            elif token == "^":
                stack.append(a ** b)
        else:
            stack.append(float(token))

    return stack[0]


expr = input("Enter expression: ")
rpn = to_rpn(expr)
print("RPN:", " ".join(rpn))
print("Result:", calc_rpn(rpn))