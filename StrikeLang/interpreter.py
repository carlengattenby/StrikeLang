import sys
import shlex

filename = sys.argv[1]
variables = {}

with open(filename, "r") as file:
    lines = file.readlines()


def getValue(token):
    if token in variables:
        return variables[token]
    elif token.isdigit():
        return int(token)
    else:
        return token


i = 0
loopStack = []

while i < len(lines):
    line = lines[i].strip()

    if line == "":
        i += 1
        continue

    tokens = shlex.split(line)
    command = tokens[0]

    if command == "ANNOUNCE":
        value = getValue(tokens[1])
        print(value)

    elif command == "SETUP":
        varName = tokens[1]
        value = getValue(tokens[2])
        variables[varName] = value

    elif command == "ROLL":
        varName = tokens[1]
        userInput = input()

        if userInput.isdigit():
            variables[varName] = int(userInput)
        else:
            variables[varName] = userInput

    elif command == "STRIKE":
        leftValue = getValue(tokens[1])
        rightValue = getValue(tokens[2])
        result = tokens[3]
        variables[result] = leftValue * rightValue

    elif command == "ADDPIN":
        leftValue = getValue(tokens[1])
        rightValue = getValue(tokens[2])
        result = tokens[3]
        variables[result] = leftValue + rightValue

    elif command == "SPARE":
        leftValue = getValue(tokens[1])
        rightValue = getValue(tokens[2])
        result = tokens[3]
        variables[result] = leftValue % rightValue

    elif command == "STACK":
        leftValue = str(getValue(tokens[1]))
        rightValue = str(getValue(tokens[2]))
        result = tokens[3]
        variables[result] = leftValue + rightValue

    elif command == "FLIPLANE":
        originalValue = str(getValue(tokens[1]))
        result = tokens[2]
        variables[result] = originalValue[::-1]

    elif command == "CHECK":
        leftValue = getValue(tokens[1])
        operator = tokens[2]
        rightValue = getValue(tokens[3])

        condition = False

        if operator == "==":
            condition = str(leftValue) == str(rightValue)

        elif operator == "!=":
            condition = str(leftValue) != str(rightValue)

        if not condition:
            i += 1
            while i < len(lines):
                skipLine = lines[i].strip()
                if skipLine == "ENDCHECK":
                    break
                i += 1

    elif command == "FRAME":
        leftValue = getValue(tokens[1])
        operator = tokens[2]
        rightValue = getValue(tokens[3])

        condition = False

        if operator == "<":
            condition = leftValue < rightValue
        elif operator == ">":
            condition = leftValue > rightValue
        elif operator == "==":
            condition = leftValue == rightValue
        elif operator == "!=":
            condition = leftValue != rightValue

        if condition:
            loopStack.append(i)
        else:
            i += 1
            while i < len(lines):
                skipLine = lines[i].strip()
                if skipLine == "ENDFRAME":
                    break
                i += 1

    elif command == "ENDFRAME":
        i = loopStack[-1] - 1
        loopStack.pop()

    i += 1