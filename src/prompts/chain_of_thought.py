from load_model import generate_response


prompt = """
Question: If a train travels 60 km in 1 hour, how far will it travel in 5 hours?

Let's think step by step:
"""
def chain_of_thought_prompt():
    response = generate_response(prompt, "gemini-2.5-flash")

    print("Prompt")
    print("-" * 50)
    print(prompt)

    print("\nResponse")
    print("-" * 50)
    print(response)


