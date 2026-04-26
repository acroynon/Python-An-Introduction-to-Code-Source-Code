# Tkinter Activities

This section of the repository contains the Graphical User Interface (GUI) versions of the programs we built step-by-step in the book. While the book focused on the core logic using the Command Line Interface (CLI), these exercises challenge you to wrap that logic in a functional window using Python's **Tkinter** library.

## Transitioning to GUIs
In these exercises, the core algorithms remain identical to the book's examples, but we have replaced `input()` with `tk.Entry` and `print()` with dynamic `tk.Label` or `messagebox` updates.

### Included Projects

1. **Student Grading System**
   - **Concepts:** Conditional logic, UI input handling.
   - **Goal:** Input a numeric score and instantly see the letter grade update on screen.

2. **Simple Login Portal**
   - **Concepts:** Tuple comparison, password masking (`show='*'`).
   - **Goal:** Authenticate users against a stored list of credentials with pop-up success/fail notifications.

3. **Guess My Number**
   - **Concepts:** Random module, state management in GUIs.
   - **Goal:** A game that provides "Higher" or "Lower" hints without restarting the application loop.

4. **Interactive To-Do List**
   - **Concepts:** List manipulation, `tk.Listbox` interaction.
   - **Goal:** Add and remove tasks visually. Highlights the difference between index-based CLI removal and selection-based GUI removal.

5. **Dynamic Config Manager**
   - **Concepts:** File I/O, Scrollable Canvas, Widget mapping.
   - **Goal:** A sophisticated tool to manage `key=value` pairs with a scrollable interface and persistent file storage.

---
*Note: These solutions serve as a reference. If your layout looks different but the logic works, you've succeeded!*