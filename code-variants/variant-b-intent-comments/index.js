// calc-lib/index.js
// Entry point for the arithmetic expression evaluator

import { processExpression } from './src/lib.js';

export function evaluate(expression) {
  try {
    const result = processExpression(expression);
    return result;
  } catch (error) {
    throw new Error(`Evaluation failed: ${error.message}`);
  }
}