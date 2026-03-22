from load_model import generate_response


prompt = """
Input: What is AI?
Output: AI is the simulation of human intelligence.

Input: What is Deep Learning?
Output: Deep learning is a subset of ML using neural networks.

Input: What is Machine Learning?
Output:
"""
def few_shot_prompt():
    response = generate_response(prompt, "gemini-2.5-flash")

    print("Prompt")
    print("-" * 50)
    print(prompt)

    print("\nResponse")
    print("-" * 50)
    print(response)


