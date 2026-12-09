from openai import OpenAI
import config

client = OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL,timeout=30)

def chat_stream(messages):
    stream = client.chat.completions.create(
        model=config.MODEL,
        messages=messages,
        stream=True,
    )
    for chunk in stream:
        if not chunk.choices:
            continue
        piece = chunk.choices[0].delta.content
        if piece:
            yield piece

def chat(messages):
    r=client.chat.completions.create(
        model=config.MODEL,
        messages=messages,

    )
    return r.choices[0].message.content