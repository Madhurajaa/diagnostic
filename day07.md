# Day 7 - Testing and Hardening

## 1. What is an edge case, and why should I think about them before coding?

An edge case is an input at the boundary of what a program normally expects. Examples include zero, negative numbers, empty input, very large numbers, or unexpected text.

I should think about edge cases before coding because bugs often happen when the program receives inputs that I did not expect. Testing these cases helps make the program more reliable.

## 2. What is the difference between catching an exception and raising one?

Catching an exception means handling an error that has already occurred using `try` and `except`.

Raising an exception means intentionally creating an error when my program detects invalid input. For example, I used `raise ValueError()` when negative values were given for distance, weight, or currency conversions.

## 3. Why is an automated test better than manually typing the same input every time?

An automated test checks the expected behavior automatically and can be run again quickly whenever the code changes.

Today I used `unittest` to create 12 tests for the converter. All 12 tests passed, so I can quickly verify that the converter still works after making changes.

## 4. What did I harden today?

I hardened the Unit Converter by rejecting negative values for distance, weight, and currency conversions using `ValueError`.

I also fixed the Word Counter so that a file containing only punctuation does not count empty strings as words.

I tested the File Organizer with a multiple-dot filename such as `archive.tar.gz`, and its dry-run correctly showed that it would move the file into the `gz` folder.
