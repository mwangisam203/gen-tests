# Lesson Plan

Use this path when you want a quick practice session.

## 1. Read

Pick one module in `learning_lab/` and read the functions from top to bottom.

## 2. Predict

Before running the tests, guess what each assertion should prove.

## 3. Run

Run the related test file with:

```bash
python -m pytest tests/test_numbers.py
```

## 4. Change

Make one tiny change, run the test again, and notice which behavior moved.

## 5. Explain

In your own words, explain:

- What data went into the function
- What data came out
- What error cases were handled

## Second Chapter

After the first pass, choose one of the newer modules and add one extra test
before changing the implementation. That habit teaches you to describe behavior
before you edit behavior.

## Push Practice

When you are ready to share work, push one commit or one small group at a time
and read the remote output before continuing.

## Small Practice Prompts

- **Numbers:** Add an edge case for averaging an empty collection and explain the chosen behavior.
- **Lists:** Write a helper that removes duplicate items while preserving their original order.
- **Text Cleanup:** Normalize extra spaces in a sentence without changing its words.
- **File Handling:** Read a small text file and count its non-empty lines.
- **Csv:** Summarize one numeric column while handling a missing value.
- **Web Parsing:** Extract links from a short HTML snippet and ignore empty targets.
- **Numpy:** Compare the shape and element-wise sum of two small arrays.
- **Command Line:** Add a helpful usage message for an invalid command-line option.
- **Booleans:** Express a set of access rules as named boolean checks.
- **Loops:** Build a running total and stop when a limit is reached.
- **Dates:** Calculate the number of days between two dates.
- **Errors:** Raise a clear error when a required input is missing.
- **Comprehensions:** Use a comprehension to keep only the words longer than a chosen size.
- **Shopping Carts:** Calculate a cart total after applying a simple discount.
- **Json:** Round-trip a small dictionary through JSON text.
- **Dataclasses:** Represent a simple book record with a dataclass.
- **Generators:** Yield items from a sequence one at a time.
- **Sorting:** Sort records by one field while keeping a predictable tie order.
- **Recursion:** Use recursion to sum the values in a nested list.
- **Sets And Tuples:** Find the shared items between two collections.
- **Paths And Environment:** Build a child path with pathlib and check whether it exists.
- **Regular Expressions:** Find all whole-number values in a short line of text.
- **Statistics:** Compute a median and describe what happens for an empty input.
- **Accounts:** Reject a withdrawal that would make an account balance negative.

## Follow-up Challenges

- **Numeric Boundaries:** Compare rounding before and after adding tax to a price.
- **Stable Deduplication:** Keep the first occurrence of each item and document how equality is checked.
- **Unicode Text:** Count visible characters in a string that contains accented letters.
- **File Paths:** Return a clear message when a requested input file is absent.
- **Csv Headers:** Make a column lookup insensitive to capitalization in its header.
- **Html Entities:** Decode common HTML entities before displaying extracted text.
- **Array Dimensions:** Reject arrays with incompatible dimensions before combining them.
- **Cli Defaults:** Choose and document a default value for an optional command-line argument.
- **Truth Tables:** List the outcomes for a small boolean expression across its input combinations.
- **Loop Counters:** Count matching items without changing the original collection.
- **Date Ranges:** Include both endpoints when counting days in a date range.
- **Error Messages:** Include the invalid value in a helpful validation error.
- **Comprehension Readability:** Rewrite a nested comprehension as a loop and compare readability.
- **Cart Quantities:** Reject a cart line with a zero or negative quantity.
- **Json Errors:** Handle malformed JSON text with a short, useful error message.
- **Dataclass Defaults:** Give a record field a safe default value.
- **Generator Exhaustion:** Show what a generator returns after all yielded items are consumed.
- **Sort Keys:** Sort names without treating uppercase and lowercase as different groups.
- **Recursive Base Cases:** Identify and describe the stopping case in a recursive helper.
- **Set Membership:** Use set membership to find values missing from a second collection.
- **Environment Defaults:** Use a fallback when an environment variable is unset or empty.
- **Regex Anchors:** Match a value only when it occupies an entire input string.
- **Statistical Outliers:** Compare a mean and median for data containing one unusually large value.
- **Account Deposits:** Reject a deposit that is zero or negative.
- **Temperature Conversion:** Round a converted temperature to a documented number of decimal places.
- **Grade Boundaries:** Check how a score exactly on a grade boundary is classified.
- **Quiz Scoring:** Return both the number correct and the total number of questions.
- **Randomness:** Allow a caller to provide a seed for repeatable random examples.
- **Search Results:** Return the first matching index and define the result when no match exists.
- **Grid Coordinates:** Validate row and column coordinates before reading a grid cell.

## Quick Review Checks

- **Function Names:** Rename a vague helper so its name states the result it returns.
- **Type Hints:** Add parameter and return annotations to one small utility function.
- **Docstrings:** Describe a helper's expected input and output in its docstring.
- **Immutable Inputs:** Confirm that a sorting helper leaves its caller's list unchanged.
- **Empty Strings:** Decide how a text parser should handle an empty string.
- **Whitespace:** Trim a value at the input boundary and keep internal spacing intact.
- **Case Handling:** Normalize case only for comparisons while preserving the original display value.
- **Duplicate Keys:** Define what happens when parsed records contain the same key twice.
- **Missing Fields:** Provide a clear result when an expected dictionary field is absent.
- **Numeric Parsing:** Reject a numeric string that contains trailing non-numeric characters.
- **Integer Division:** Choose whether a ratio should return an integer or a decimal value.
- **Rounding Policy:** Document how halfway values are rounded in a money example.
- **Sorting Ties:** Specify a second sort key so equal primary values have a stable order.
- **Collection Copies:** Show when making a shallow copy protects a caller's input.
- **Nested Data:** Handle a missing nested dictionary without raising an unclear exception.
- **Resource Cleanup:** Use a context manager when opening a file in a helper.
- **Encoding:** Read a text fixture with an explicit character encoding.
- **Line Endings:** Parse the same text correctly with either newline convention.
- **Csv Spacing:** Remove extra whitespace from CSV headers before matching a column.
- **Json Types:** Describe how JSON arrays and objects map to Python values.
- **Date Parsing:** Return a helpful error when a date string does not match its format.
- **Timezone Awareness:** Keep timezone-aware and naive datetime values from being mixed.
- **Regex Groups:** Use a named group to make one parsed field easier to understand.
- **Validation Order:** Check cheap input constraints before performing more involved work.
- **Exception Scope:** Catch only the specific exception a helper knows how to handle.
- **Return Shapes:** Keep a helper's success and failure return values easy to distinguish.
- **Constant Values:** Give a repeated threshold a descriptive module-level name.
- **Small Functions:** Extract one well-named step from a function that handles two tasks.
- **Example Output:** Add a short example showing the output of a command-line lesson.
- **Lesson Summary:** Summarize one lesson in a sentence that names its main Python concept.
