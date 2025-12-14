# Block Diagram Task Instructions

**Participant ID:** __________

---

## Task Overview

You will read the source code of a small JavaScript library module called **calc-lib**, which evaluates arithmetic expressions. Your task is to construct a **block diagram** that shows the internal components of this module and how control flows between them.

---

## What is calc-lib?

**calc-lib** is a simple arithmetic expression evaluator. It accepts strings containing numbers, arithmetic operators (+, -, *, /), and parentheses, and returns the computed result.

### Examples:
- Input: `"2 + (3 - 1)"` → Output: `4`
- Input: `"10 / 2"` → Output: `5`
- Input: `"2 + (3 - )"` → Error: malformed expression

---

## Your Task

You will construct a block diagram for **two specific scenarios**:

### Scenario 1: Success Case
**Input:** `"2 + (3 - 1)"`

This expression is valid and should be successfully evaluated to produce the result `4`.

### Scenario 2: Error Case  
**Input:** `"2 + (3 - )"`

This expression has unbalanced parentheses and is malformed, so it should trigger an error condition.

---

## Materials Provided

You will receive:

1. **Source Code:** The calc-lib module (printed on paper)
2. **Block Diagram Template:** A page with empty boxes for placing components
3. **Label Sheet:** A list of component names you can use
4. **This Instruction Sheet**

---

## Step-by-Step Procedure

### Step 1: Read the Code (10-15 minutes)

Carefully read through the source code of calc-lib. You may:
- Underline or highlight parts of the code
- Make notes in the margins
- Read through the code multiple times

**Important:** Do NOT use any external tools, IDEs, or internet resources. Work only with the printed materials.

### Step 2: Place Component Labels (5 minutes)

Using the **Label Sheet**, place component names into the boxes on the **Block Diagram Template**. 

- Each box represents one internal component of the library
- Use ONLY the component names provided on the Label Sheet
- You do NOT need to use all available labels
- You MAY leave some boxes empty
- Place labels based on your understanding of what components exist inside calc-lib

### Step 3: Draw Success Flow (5 minutes)

Draw **solid arrows (→)** between boxes to show how control flows through components when processing the **success case** input `"2 + (3 - 1)"`.

- Start from the entry point
- Show the sequence of components that are activated
- End at the component that produces the final output

### Step 4: Draw Error Flow (5 minutes)

Draw **dashed arrows (⇢)** to show how control flows when processing the **error case** input `"2 + (3 - )"`.

- The error flow may share some components with the success flow
- The error flow will diverge from the success flow at some point
- Show where the error is detected and how it is handled

---

## Important Guidelines

✓ **DO:**
- Base your diagram on your understanding from reading the code
- Use only the component labels provided on the Label Sheet
- Draw arrows to show the flow of control between components
- Feel free to ask the researcher if you have questions about the **task format** or **diagram notation**

✗ **DO NOT:**
- Add new component names not on the Label Sheet
- Use any external tools, internet, or AI assistants
- Ask the researcher for help understanding the code itself
- Worry about getting everything "perfect" – we want to see YOUR understanding

---

## Legend

**Solid Arrow (→):** Normal flow (success case)  
**Dashed Arrow (⇢):** Error flow (error case)

---

## Time Limit

You have approximately **20-25 minutes** to complete this task. The researcher will let you know when time is running out. Work at a comfortable pace – it's okay if you don't finish everything perfectly.

---

## Questions?

If you have any questions about:
- What you're supposed to do
- How to fill out the diagram
- The notation or format

Please ask the researcher NOW before you begin reading the code.

---

**When you're ready, please begin by reading the source code.**

*Good luck!*