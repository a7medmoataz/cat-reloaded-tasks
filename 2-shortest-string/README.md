# Shortest String

Returns the shortest string from a list of strings.

## The problem
Given a list of strings, return the shortest one.
Input: ["code", "backend", "ai", "circle"]
Output: "ai"

## Approach
- Start with the first element as the current shortest.
- Loop through the rest and replace it whenever a shorter string is found.
- If the list is empty, return null instead of crashing.

## Run
node index.js

## Edge cases handled
- Empty list returns null, and the program prints a clear message.
- The program never reads .length from a null value.