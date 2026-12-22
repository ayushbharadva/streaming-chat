import os
import time

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

model_client = OpenAI(
    base_url=os.environ["MODEL_BASE_URL"],
    api_key=os.environ["MODEL_API_KEY"],
)

request_settings = {
    "model": os.environ["MODEL_NAME"],
    "messages": [{"role": "user", "content": "Explain what an API is in about 80 words."}],
    "reasoning_effort": "none",
    "temperature": 0,  # keeps both answers nearly identical, so the comparison is fair
}


def print_report(first_text_seconds, total_seconds, answer_tokens):
    print(f"\n  First text on screen: {first_text_seconds:.1f}s")
    print(f"  Total time:           {total_seconds:.1f}s")
    print(f"  Answer tokens:        {answer_tokens}\n")


def answer_all_at_once():
    start_time = time.perf_counter()
    response = model_client.chat.completions.create(**request_settings)
    total_seconds = time.perf_counter() - start_time

    print(response.choices[0].message.content)
    print_report(total_seconds, total_seconds, response.usage.completion_tokens)


def answer_piece_by_piece():
    start_time = time.perf_counter()
    first_text_seconds = None
    stream = model_client.chat.completions.create(
        **request_settings,
        stream=True,
        stream_options={"include_usage": True},
    )

    for chunk in stream:
        # The last chunk carries the token count and no text.
        if chunk.usage:
            answer_tokens = chunk.usage.completion_tokens
        if chunk.choices and chunk.choices[0].delta.content:
            if first_text_seconds is None:
                first_text_seconds = time.perf_counter() - start_time
            print(chunk.choices[0].delta.content, end="", flush=True)

    total_seconds = time.perf_counter() - start_time
    print()
    print_report(first_text_seconds, total_seconds, answer_tokens)


# Loads the model into memory first, so loading time doesn't count against either method.
model_client.chat.completions.create(**request_settings, max_tokens=1)

print("WITHOUT STREAMING")
answer_all_at_once()

print("WITH STREAMING")
answer_piece_by_piece()
