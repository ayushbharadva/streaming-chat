import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

model_client = OpenAI(
    base_url=os.environ["MODEL_BASE_URL"],
    api_key=os.environ["MODEL_API_KEY"],
)


def ask_model(messages):
    response = model_client.chat.completions.create(
        model=os.environ["MODEL_NAME"],
        messages=messages,
        reasoning_effort="none",  # skips the hidden "thinking" text, so answers come faster
    )
    print(f"  Messages sent: {len(messages)}")
    print(f"  Tokens sent:   {response.usage.prompt_tokens}")
    print(f"  Answer:        {response.choices[0].message.content}\n")
    return response.choices[0].message.content


introduction = {"role": "user", "content": "Hi, my name is Asha. Reply in one short sentence."}
name_question = {"role": "user", "content": "What is my name? Reply in one short sentence."}

print("CALL 1: introduce myself")
introduction_answer = ask_model([introduction])

print("CALL 2: ask for my name, sending only the new question")
ask_model([name_question])

print("CALL 3: ask for my name, sending the whole conversation")
ask_model([
    introduction,
    {"role": "assistant", "content": introduction_answer},
    name_question,
])
