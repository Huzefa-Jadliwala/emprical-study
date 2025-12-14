# Ground Truth Architecture
## calc-lib Module

**Version:** 1.0  
**Purpose:** Reference model for scoring participant block diagrams

---

## Component Inventory

### True Components (7)

The calc-lib module contains exactly **7 internal components**:

1. **Input Reader** - Accepts and prepares raw expression string (`readInput` function)
2. **Shape Checker** - Validates parenthesis balance and basic syntax (`checkShape` function)
3. **Group Solver** - Recursively evaluates parenthesized sub-expressions (`solveGroups` function)
4. **Operator Chooser** - Selects appropriate arithmetic operation (`chooseOperator` function)
5. **Compute** - Performs arithmetic calculation (`compute` function)
6. **Printer** - Formats successful output (`print` function)
7. **Logger** - Records errors and diagnostic information (`log` function)

### Decoy Components (3)

These components do **NOT** exist in calc-lib:

8. **Cache** - No caching mechanism exists
9. **Network Client** - No network operations
10. **Auth** - No authentication or authorization

---

## Control Flow: Success Case

**Input:** `"2 + (3 - 1)"`  
**Expected Output:** `4`

### Flow Sequence (6 edges):

```
evaluate (entry)
    ↓
Input Reader ───────→ reads "2 + (3 - 1)"
    ↓
Shape Checker ──────→ validates parentheses (balanced ✓)
    ↓
Group Solver ───────→ solves "(3 - 1)" = 2, then processes "2 + 2"
    ↓
Operator Chooser ───→ identifies "+" operator
    ↓
Compute ────────────→ calculates 2 + 2 = 4
    ↓
Printer ────────────→ returns 4
```

### Directed Edges (Success):
1. Input Reader → Shape Checker
2. Shape Checker → Group Solver
3. Group Solver → Operator Chooser
4. Operator Chooser → Compute
5. Compute → Printer
6. Printer → (end/return)

**Total: 6 correct success-flow edges**

---

## Control Flow: Error Case

**Input:** `"2 + (3 - )"`  
**Expected Behavior:** Error due to unbalanced/malformed expression

### Flow Sequence (3 edges):

```
evaluate (entry)
    ↓
Input Reader ───────→ reads "2 + (3 - )"
    ↓
Shape Checker ──────→ detects unbalanced parentheses (✗)
    ⇢ (dashed)
Logger ─────────────→ logs error, throws exception
```

### Directed Edges (Error):
1. Input Reader → Shape Checker
2. Shape Checker ⇢ Logger (dashed/error flow)
3. Logger → (end/throw)

**Total: 3 correct error-flow edges**

**Note:** The error flow diverges after Shape Checker. Components Group Solver, Operator Chooser, Compute, and Printer are NOT activated in the error case.

---

## Architecture Diagram

```
┌──────────────────┐
│ evaluate (entry) │
└────────┬─────────┘
         │
         ▼
┌────────────────┐
│  Input Reader  │
└────────┬───────┘
         │
         ▼
┌────────────────┐
│ Shape Checker  │────⇢ (error detected)
└────────┬───────┘                │
         │ (valid)                ▼
         ▼                 ┌─────────────┐
┌────────────────┐         │   Logger    │
│  Group Solver  │         └─────────────┘
└────────┬───────┘         (error flow ends)
         │
         ▼
┌──────────────────┐
│ Operator Chooser │
└────────┬─────────┘
         │
         ▼
┌────────────────┐
│    Compute     │
└────────┬───────┘
         │
         ▼
┌────────────────┐
│    Printer     │
└────────────────┘
(success flow ends)
```

---

## Component-Function Mapping

| Component | Function Name | File Location |
|-----------|--------------|---------------|
| Input Reader | `readInput()` | src/lib.js |
| Shape Checker | `checkShape()` | src/lib.js |
| Group Solver | `solveGroups()` | src/lib.js |
| Operator Chooser | `chooseOperator()` | src/lib.js |
| Compute | `compute()` | src/lib.js |
| Printer | `print()` | src/lib.js |
| Logger | `log()` | src/lib.js |

---

## Expected Participant Challenges

Based on the code structure, participants might:

1. **Miss the Logger** - Only called in error paths, might be overlooked
2. **Include Cache** - Plausible optimization that doesn't exist
3. **Confuse tokenize() with Input Reader** - tokenize is a helper, not a separate component
4. **Merge Group Solver and Compute** - Both do calculations, but serve different roles
5. **Miss divergent flows** - May not clearly separate success/error paths

---

## Scoring Notes

- Components are scored by correct identification (present in diagram)
- Flows are scored by correct directed edges
- Missing true components = 0 points (not -1)
- Including decoys = -1 point each
- Incorrect edges (not in ground truth) = -1 point each

**Maximum Score:** 7 (components) + 6 (success edges) + 3 (error edges) = **16 points**

---

*This document serves as the authoritative reference for scoring participant diagrams.*