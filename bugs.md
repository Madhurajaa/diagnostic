## Bug 1
I noticed that the program crashed when it searched for an author who wasn't in the list. The variable `found` was only created if a matching author was found. When no match existed, Python gave an error. I fixed this by setting `found = None` before the loop so the function returns `None` if the author isn't found.

## Bug 2
I noticed that the stock value wasn't being displayed correctly. The program was replacing the total value on every loop instead of adding all the books together. Also, the price was stored as text, so I converted it to an integer before doing the calculation. After these changes, the total stock value was calculated correctly.