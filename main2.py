from llm import chat_stream

message = []

while True:
    q=input("\n我:")
    if q in ("q","Q","退出"):
        break

    message.append({"role": "user", "content": q})

    answer=""
    print("AI:", end="", flush=True)
    try:
        for piece in chat_stream(message):

            answer+=piece
            print(piece,end="",flush=True)
    except Exception as e:
        print("\n出错了！")

    message.append({"role": "assistant", "content": answer})

