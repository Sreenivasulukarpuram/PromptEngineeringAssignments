from load_model import generate_response


prompt = """
Q: What is Python?
A: Python is a programming language.

Q: What is Java?
A: Java is an object-oriented programming language.

Q: What is C++?
A: C++ is a high-performance programming language.

Q: What is Go?
A:
"""

def multi_shot_prompt():
    response = generate_response(prompt, "gemini-2.5-flash")

    print("Prompt")
    print("-" * 50)
    print(prompt)

    print("\nResponse")
    print("-" * 50)
    print(response)


