import os
import time

from dotenv import load_dotenv
from google import genai


# Load .env file
load_dotenv()


# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")


# Create Gemini client
client = genai.Client(api_key=api_key)


def debug_code(language, code):

    # AI prompt
    prompt = f"""
You are Code Doctor AI, an advanced programming debugger and code reviewer.

Programming Language: {language}

Analyze the following code deeply.

The code may be:
- Beginner level
- Intermediate level
- Advanced level
- A difficult competitive programming problem
- A real-world programming project

Do NOT assume that the code is simple.

CODE:
{code}


IMPORTANT ANALYSIS RULES:

1. Analyze the code according to the selected programming language.

2. Find syntax errors.

3. Find logical errors.

4. Find runtime errors.

5. Find incorrect algorithms.

6. Check edge cases.

7. Check possible undefined behavior.

8. Check memory-related problems when relevant.

9. Check performance problems when relevant.

10. Do not invent errors. Only report problems that actually exist.


FOR C++ CODE, CHECK THESE WHEN RELEVANT:

- Classes and objects
- Constructors and destructors
- Inheritance
- Polymorphism
- Virtual functions
- Pointers
- References
- Memory management
- Arrays
- Strings
- Recursion
- STL
- vector
- map
- unordered_map
- set
- unordered_set
- stack
- queue
- priority_queue
- iterators
- templates
- exceptions
- file handling
- modern C++ features
- time complexity
- space complexity
- segmentation faults
- invalid memory access
- infinite loops
- integer overflow


FOR C CODE, CHECK THESE WHEN RELEVANT:

- Pointers
- Arrays
- Strings
- Structures
- Functions
- Recursion
- malloc
- calloc
- realloc
- free
- Memory leaks
- Buffer problems
- Undefined behavior
- Loops
- Time complexity
- Space complexity


FOR PYTHON CODE, CHECK THESE WHEN RELEVANT:

- Syntax
- Logic
- Exceptions
- Lists
- Dictionaries
- Sets
- Functions
- Classes
- Recursion
- File handling
- Performance
- Infinite loops


FOR JAVA CODE, CHECK THESE WHEN RELEVANT:

- Classes
- Objects
- Inheritance
- Interfaces
- Exceptions
- Collections
- Threads
- Memory
- Loops
- Algorithm efficiency


FOR JAVASCRIPT CODE, CHECK THESE WHEN RELEVANT:

- Syntax
- Variables
- Scope
- Functions
- Promises
- Async/await
- DOM
- Events
- Logic
- Runtime errors
- Performance


IMPORTANT:

If the code is already correct, clearly say:

"The code is correct."

Do not create fake errors.

Preserve the original purpose of the program.

Do not unnecessarily rewrite correct code.

For difficult programs, perform a deeper analysis instead of giving
a basic beginner-level answer.


Give the answer using exactly these sections:


## 🔍 Problem

Explain every important problem found.

Mention the relevant line or code section when possible.


## 🔧 Fixed Code

Give the COMPLETE corrected code.

Do NOT give only the changed lines.


## 📖 Explanation

Explain the important corrections step-by-step
using simple language.


## 🧪 Test Case

Give useful test cases.

Include at least one edge case when appropriate.

Show the expected output.


## ⚡ Complexity

Give the time complexity and space complexity
when they are relevant.


## 💡 Tip

Give one useful programming tip related to the code.


Remember:

- Match the selected programming language exactly.
- Do not invent errors.
- Do not unnecessarily change correct code.
- Preserve the original purpose of the program.
- Analyze difficult code deeply.
"""


    # Number of attempts if Gemini temporarily returns 503
    max_attempts = 4


    for attempt in range(max_attempts):

        try:

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt,
                config={
                    "max_output_tokens": 4096
                }
            )

            return response.text


        except Exception as e:

            error_text = str(e)


            # Gemini temporarily unavailable
            if "503" in error_text or "UNAVAILABLE" in error_text:

                if attempt < max_attempts - 1:

                    wait_time = 2 ** attempt

                    print(
                        "\nGemini is temporarily busy."
                    )

                    print(
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)


                else:

                    return (
                        "Gemini is temporarily unavailable right now.\n\n"
                        "The request was retried several times, "
                        "but Gemini did not become available.\n\n"
                        "Please try again after a short while."
                    )


            else:

                # Other errors
                raise