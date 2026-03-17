# Prompt Engineering Techniques: Zero-shot, One-shot, Few-shot & Chain-of-Thought

## Project Overview

This project demonstrates different prompting techniques used in Large Language Models (LLMs) and compares their effectiveness on simple and multi-step reasoning tasks.

The goal is to understand:

* When a prompting technique works
* When it fails
* How structured prompting improves reasoning

---

## Prompting Techniques Covered

### 1. Zero-shot Prompting

No examples are provided. The model relies entirely on its pre-trained knowledge.

Works well for:

* Simple tasks like translation

Limitations:

* Struggles with multi-step reasoning problems

---

### 2. One-shot Prompting

A single example is provided to guide the model.

Benefit:

* Helps the model understand the expected structure and improves reasoning

---

### 3. Few-shot Prompting

Multiple examples are provided to reinforce the pattern.

Benefit:

* Produces more consistent and reliable outputs

---

### 4. Chain-of-Thought (CoT) Prompting

Uses instructions like “Let’s think step by step”.

Benefit:

* Encourages step-by-step reasoning
* Improves performance on complex problems

---

## Experiment Design

Two types of tasks were used:

### Simple Task

Translate:
"Good morning" → French

This works well even with zero-shot prompting.

---

### Complex Task (Multi-step Reasoning)

A shopkeeper:

* Gives a 10% discount on ₹500
* Then adds 5% tax

This requires:

1. Calculating the discount
2. Applying tax on the discounted price
3. Computing the final price

---

## Key Observations

* Zero-shot prompting works well for simple tasks
* It struggles with multi-step reasoning
* Adding “Let’s think step by step” improves reasoning significantly
* One-shot prompting improves structure
* Few-shot prompting gives the most consistent results

---

## Expected Answer (Reasoning)

Step 1: 10% discount on 500 = 50
Step 2: Price after discount = 450
Step 3: 5% tax on 450 = 22.5
Final Answer = 472.5

---

## Code Explanation

### display() function

```python
def display(title, prompt):
```

This function is used to format the output.

* `title` represents the name of the prompting technique
* `prompt` contains the actual prompt

It helps in keeping the output clean and readable.

---

### Function Overview

Each prompting technique is implemented as a separate function:

* `zero_shot_examples()` shows where zero-shot works and where it fails
* `zero_shot_cot()` improves reasoning using step-by-step thinking
* `one_shot()` uses a single example
* `few_shot()` uses multiple examples

---

### Main Execution Block

```python
if __name__ == "__main__":
```

This ensures that all functions run when the script is executed directly.

---

## Project Structure

```
prompting-techniques/
│
├── prompting_techniques.py
├── README.md
├── .gitignore
├── outputs/
│   ├── output1.png
│   ├── output2.png
```

---

## Output Screenshots

Screenshots of the outputs are stored in the `outputs/` folder.

---

## Key Learning

Prompt design has a direct impact on model performance.
Structured prompting techniques significantly improve reasoning and accuracy.

---

## Author

Jyothsna MSRL
