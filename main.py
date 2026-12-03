from llm import chat_stream

messages = []

while True:
    q = input("\n你：")
    if q in ("q", "退出"):
        break

    messages.append({"role": "user", "content": q})

    print("AI：", end="", flush=True)
    answer = ""
    try:
        for piece in chat_stream(messages):
            answer += piece
            print(piece, end="", flush=True)
    except Exception as e:
        print("\n出错了",e)

    messages.append({"role": "assistant", "content": answer})