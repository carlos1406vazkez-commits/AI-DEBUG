import ollama


def generate_ai_actions(
    user_log,
    retrieved_cases
):

    context = ""

    for case in retrieved_cases:

        issue = case["data"]

        context += f"""

TEST:
{issue.get('test_name')}

SYMPTOM:
{issue.get('symptom_description')}

FAIL ANALYSIS:
{issue.get('fail_analysis')}

ACTIONS:
{issue.get('troubleshooting_actions')}
"""

    prompt = f"""
You are an expert datacenter troubleshooting AI.

A technician reported this issue:

{user_log}

Here are similar troubleshooting cases:

{context}

Analyze the issue and generate:

1. Most probable root cause
2. Possible affected hardware
3. Recommended troubleshooting steps
4. Most probable repair action

Do NOT just repeat the retrieved cases.
Reason about the issue like a senior debug engineer.
"""

    response = ollama.chat(

        model="llama3",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]