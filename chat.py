import os 
from dotenv import load_dotenv
from openai import OpenAI
# for loading env variables from .env file
load_dotenv()
print("API KEY FOUND:", os.getenv("OPENAI_API_KEY") is not None)
# create an instance of the OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ]
    )
    return response.choices[0].message.content

while True:
    user_input = input("Enter your prompt (or 'exit' to quit): ")
    if user_input.lower() == 'exit':    
        break
    response = chat(user_input)
    print("AI:", response)                