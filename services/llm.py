"""
LLM generation module.

Takes retrieved document chunks and the user question,
then generates a grounded answer.
"""

from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama


def generate_answer(question: str, docs):
    """
    Generates an answer using retrieved context.
    """

    # Combine retrieved chunks into one context string
    context = "\n\n".join([doc.page_content for doc in docs])

    # Prompt template to force grounded answers
    prompt_template = """
Answer the question using ONLY the context below.

If the answer is not contained in the context, say "I don't know".

Context:
{context}

Question:
{question}

Answer:
"""

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=prompt_template
    )

    final_prompt = prompt.format(
        context=context,
        question=question
    )

    # Local LLM using Ollama (you can change later)
    llm = Ollama(model="tinyllama")

    answer = llm.invoke(final_prompt)

    return answer