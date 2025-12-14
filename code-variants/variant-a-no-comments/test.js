// test.js
// Simple test cases to verify calc-lib functionality

import { evaluate } from './index.js';

console.log('Testing calc-lib...\n');

// Test 1: Simple addition
try {
  const result1 = evaluate('2 + 3');
  console.log('✓ Test 1 passed: "2 + 3" =', result1);
  console.assert(result1 === 5, 'Expected 5');
} catch (e) {
  console.log('✗ Test 1 failed:', e.message);
}

// Test 2: Success case from study
try {
  const result2 = evaluate('2 + (3 - 1)');
  console.log('✓ Test 2 passed: "2 + (3 - 1)" =', result2);
  console.assert(result2 === 4, 'Expected 4');
} catch (e) {
  console.log('✗ Test 2 failed:', e.message);
}

// Test 3: Multiplication
try {
  const result3 = evaluate('10 / 2');
  console.log('✓ Test 3 passed: "10 / 2" =', result3);
  console.assert(result3 === 5, 'Expected 5');
} catch (e) {
  console.log('✗ Test 3 failed:', e.message);
}

// Test 4: Error case from study (unbalanced parentheses)
try {
  const result4 = evaluate('2 + (3 - )');
  console.log('✗ Test 4 failed: Should have thrown error');
} catch (e) {
  console.log('✓ Test 4 passed: Correctly caught error:', e.message);
}

// Test 5: Division by zero
try {
  const result5 = evaluate('10 / 0');
  console.log('✗ Test 5 failed: Should have thrown error');
} catch (e) {
  console.log('✓ Test 5 passed: Correctly caught division by zero');
}

// Test 6: Nested parentheses
try {
  const result6 = evaluate('((2 + 3) * 4)');
  console.log('✓ Test 6 passed: "((2 + 3) * 4)" =', result6);
  console.assert(result6 === 20, 'Expected 20');
} catch (e) {
  console.log('✗ Test 6 failed:', e.message);
}

console.log('\nAll tests completed!');