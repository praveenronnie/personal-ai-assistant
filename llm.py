import ollama


def generate_response(question, context):
    prompt = f"""
        You are a document assistant.

        Use ONLY the context below.

        Based on the context answer the question. 
        If unable to answer say "I couldn't find the answer"

        Context:
        {context}

        Question:
        {question}

        Rule:
        - sound human and professional tone.
        - dont use the exact sentences in the context, formulate your own sentences

        Answer:
        """

    llm = ollama.chat(
        model="llama3.1",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        stream=True,
    )

    for chunks in llm:
        if "message" in chunks:
            content = chunks["message"]["content"]
            print(content, end="", flush=True)
            yield content
