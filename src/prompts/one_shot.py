from load_model import generate_response


prompt = """
Example:
Input: What is AI?
Output: AI is the simulation of human intelligence.

Now:
Input: What is Machine Learning?
Output:
"""

def one_shot_prompt():
    response = generate_response(prompt, "gemini-2.5-flash")

    print("Prompt")
    print("-" * 50)
    print(prompt)

    print("\nResponse")
    print("-" * 50)
    print(response)


