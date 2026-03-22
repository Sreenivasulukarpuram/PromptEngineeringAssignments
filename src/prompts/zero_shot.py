from load_model import generate_response


prompt = """
Explain machine learning in simple terms.
"""
def zero_shot_prompt():
    response = generate_response(prompt, "gemini-2.5-flash")

    print("Prompt")
    print("-" * 50)
    print(prompt)

    print("\nResponse")
    print("-" * 50)
    print(response)


