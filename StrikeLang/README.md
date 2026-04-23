# StrikeLang

StrikeLang is a bowling themed interpreted programming language built in Python.

## Commands

### ANNOUNCE
Prints a value to the console.

Example:\
`ANNOUNCE "Hello"`\
`ANNOUNCE name`

---

### ROLL
Takes user input and stores it in a variable.

Example:\
`ROLL name`

---

### SETUP
Creates or updates a variable.

Example:\
`SETUP x 5`\
`SETUP name "Bowler"`

---

### STRIKE
Multiplies two values and stores the result.

Example:\
`STRIKE a b result`

---

### ADDPIN
Adds two values and stores the result.

Example:\
`ADDPIN a b result`

---

### SPARE
Finds the remainder of division.

Example:\
`SPARE a b result`

---

### CHECK / ENDCHECK
Runs code if a condition is true.

Example:\
`CHECK x == y`\
`ANNOUNCE "Equal"`\
`ENDCHECK`

---

### FRAME / ENDFRAME
Loops while a condition is true.

Example:\
`FRAME i < 5`\
`ANNOUNCE i`\
`ADDPIN i 1 i`\
`ENDFRAME`

---

### STACK
Combines two strings.

Example:
`STACK a b result`

---

### FLIPLANE
Reverses a string.

Example:\
`FLIPLANE text reversed`

## How to Run

Run the interpreter using:

`python interpreter.py programs/filename.txt`

Example:

`python interpreter.py programs/helloworld.txt`

## Key Features

StrikeLang supports:
- Variables
- Integer and string data types
- User input and output
- Arithmetic operations
- Conditional statements
- Loops
- Basic string operations