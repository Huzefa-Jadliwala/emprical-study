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


function readInput(expr) {
  return expr.trim();
}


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


function chooseOperator(tokens) {
  for (let token of tokens) {
    if ('+-*/'.includes(token)) {
      return token;
    }
  }
  return null;
}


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


function print(result) {
  return result;
}


function log(message) {
  console.error(`[calc-lib] ${message}`);
}