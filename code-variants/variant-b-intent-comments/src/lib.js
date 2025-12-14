// calc-lib/src/lib.js

export function processExpression(expr) {
  const input = readInput(expr);
  
  if (!checkShape(input)) {
    log('Invalid expression structure');
    throw new Error('Malformed expression');
  }
  
  const tokens = tokenize(input);
  const processed = solveGroups(tokens);
  const operator = chooseOperator(processed);
  const result = compute(processed[0], operator, processed[2]);
  
  return print(result);
}

/**
 * PURPOSE: Accepts and prepares the raw expression string for processing
 * INPUTS: expr (string) - raw expression from user
 * OUTPUTS: string - trimmed expression ready for validation
 * ERRORS: None
 */
function readInput(expr) {
  return expr.trim();
}

/**
 * PURPOSE: Validates the structure of the expression, checking for balanced parentheses
 * INPUTS: input (string) - the expression to validate
 * OUTPUTS: boolean - true if parentheses are balanced and structure is valid, false otherwise
 * ERRORS: None (returns false on invalid structure)
 */
function checkShape(input) {
  let depth = 0;
  for (let char of input) {
    if (char === '(') depth++;
    if (char === ')') depth--;
    if (depth < 0) return false;
  }
  return depth === 0;
}

function tokenize(input) {
  const tokens = [];
  let current = '';
  
  for (let char of input) {
    if (char === ' ') continue;
    if ('+-*/'.includes(char) || char === '(' || char === ')') {
      if (current) tokens.push(current);
      tokens.push(char);
      current = '';
    } else {
      current += char;
    }
  }
  if (current) tokens.push(current);
  return tokens;
}

/**
 * PURPOSE: Recursively processes parenthesized sub-expressions from innermost to outermost
 * INPUTS: tokens (array) - tokenized expression containing numbers, operators, and parentheses
 * OUTPUTS: array - simplified tokens with all groups resolved to their computed values
 * ERRORS: May throw if nested computation encounters errors
 */
function solveGroups(tokens) {
  while (tokens.includes('(')) {
    const start = tokens.lastIndexOf('(');
    let end = start;
    
    for (let i = start; i < tokens.length; i++) {
      if (tokens[i] === ')') {
        end = i;
        break;
      }
    }
    
    const group = tokens.slice(start + 1, end);
    const op = chooseOperator(group);
    const value = compute(parseFloat(group[0]), op, parseFloat(group[2]));
    
    tokens.splice(start, end - start + 1, value.toString());
  }
  
  return tokens;
}

/**
 * PURPOSE: Identifies the arithmetic operator in a set of tokens
 * INPUTS: tokens (array) - array of tokens containing numbers and an operator
 * OUTPUTS: string - the operator character (+, -, *, /) or null if none found
 * ERRORS: None (returns null if no operator present)
 */
function chooseOperator(tokens) {
  for (let token of tokens) {
    if ('+-*/'.includes(token)) {
      return token;
    }
  }
  return null;
}

/**
 * PURPOSE: Performs the arithmetic calculation for two operands and an operator
 * INPUTS: a (number) - first operand
 *         operator (string) - one of +, -, *, /
 *         b (number) - second operand
 * OUTPUTS: number - result of the calculation
 * ERRORS: Throws Error on division by zero or invalid operator
 */
function compute(a, operator, b) {
  switch (operator) {
    case '+': return a + b;
    case '-': return a - b;
    case '*': return a * b;
    case '/': 
      if (b === 0) {
        log('Division by zero attempted');
        throw new Error('Division by zero');
      }
      return a / b;
    default:
      log(`Unknown operator: ${operator}`);
      throw new Error('Invalid operator');
  }
}

/**
 * PURPOSE: Formats the final result for output
 * INPUTS: result (number) - computed result
 * OUTPUTS: number - formatted result (currently returns as-is)
 * ERRORS: None
 */
function print(result) {
  return result;
}

/**
 * PURPOSE: Records error messages and diagnostic information
 * INPUTS: message (string) - error or diagnostic message
 * OUTPUTS: None (logs to console.error)
 * ERRORS: None
 */
function log(message) {
  console.error(`[calc-lib] ${message}`);
}