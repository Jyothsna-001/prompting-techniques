def display(title, prompt):
    print("\n" + "="*50)
    print(title)
    print("="*50)
    print(prompt)


def zero_shot_examples():
    # Simple task
    prompt1 = "Translate 'Good morning' to French."
    display("ZERO SHOT - SIMPLE TASK (WORKS)", prompt1)

    # Complex task
    prompt2 = "A shopkeeper gives a 10% discount on ₹500, then adds 5% tax. What is the final price?"
    display("ZERO SHOT - COMPLEX TASK (MAY FAIL)", prompt2)


def zero_shot_cot():
    prompt = """
Let's think step by step.

A shopkeeper gives a 10% discount on ₹500, then adds 5% tax.

Expected Output:
Step 1: 10% discount on 500 = 50
Step 2: Price after discount = 450
Step 3: 5% tax on 450 = 22.5
Final Answer = 472.5
"""
    display("ZERO SHOT CHAIN-OF-THOUGHT (IMPROVED REASONING)", prompt)


def one_shot():
    prompt = """
Example:
Original Price = 100
Step 1: 10% discount → 90
Step 2: 5% tax → 94.5
Final Answer = 94.5

Now solve:
Original Price = 500
A shopkeeper gives a 10% discount, then adds 5% tax.

Expected Output:
Step 1: 10% discount → 450
Step 2: 5% tax → 472.5
Final Answer = 472.5
"""
    display("ONE SHOT PROMPTING (WITH SINGLE EXAMPLE)", prompt)


def few_shot():
    prompt = """
Example 1:
Original Price = 100
Step 1: 10% discount → 90
Step 2: 5% tax → 94.5
Final Answer = 94.5

Example 2:
Original Price = 200
Step 1: 10% discount → 180
Step 2: 5% tax → 189
Final Answer = 189

Now solve:
Original Price = 500
A shopkeeper gives a 10% discount, then adds 5% tax.

Expected Output:
Step 1: 10% discount → 450
Step 2: 5% tax → 472.5
Final Answer = 472.5
"""
    display("FEW SHOT PROMPTING (MULTIPLE EXAMPLES)", prompt)


if __name__ == "__main__":
    zero_shot_examples()
    zero_shot_cot()
    one_shot()
    few_shot()