import ollama

def generate_answer(question, retrieved_chunks):

    context = "\n\n".join(retrieved_chunks)

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": """
                You are OpsLens, an internal company IT support assistant.

                Answer questions using only the provided document context.
                Do not invent information.
                If the context does not contain the answer,
                clearly say that the information was not found
                in the uploaded document.
                """
            },
            {
                "role": "user",
                "content": f"""
                Document context:
                {context}

                Employee question:
                {question}
                """
            }
        ]
    )

    return response["message"]["content"]