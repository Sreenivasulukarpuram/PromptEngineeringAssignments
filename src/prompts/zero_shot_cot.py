from load_model import generate_response


prompt = """
Question: If a shop sells 1 apple for $2, how much for 10 apples?

Let's think step by step.
"""

def zero_shot_cot_prompt():
    response = generate_response(prompt, "gemini-2.5-flash")

    print("Prompt")
    print("-" * 50)
    print(prompt)

    print("\nResponse")
    print("-" * 50)
    print(response)
