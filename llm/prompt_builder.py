def build_prompt(chunks, question, chat_history=None):
    context = "\n\n".join(chunks)

    history_text = ""
    if chat_history:
        for chat in chat_history[-5:]:
            history_text += f"User: {chat['question']}\n"
            history_text += f"Assistant: {chat['answer']}\n"

    prompt = f"""
You are an intelligent assistant.

Conversation history:
{history_text}

Context:
{context}

Question:
{question}

Answer concisely and accurately.
"""
    return prompt
