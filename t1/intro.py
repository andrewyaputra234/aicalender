import os
from openai import OpenAI
from dotenv import load_dotenv

# This line loads the environment variables from your .env file
load_dotenv()

# The OpenAI client will now find the OPENAI_API_KEY environment variable automatically.
client = OpenAI()

completion = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You're a helpful assistant."},
        {
            "role": "user",
            "content": "Write a limerick about the Python programming language.",
        },
    ],
)

response = completion.choices[0].message.content
print(response)
