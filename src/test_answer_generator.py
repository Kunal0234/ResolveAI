from src.retriever import retrieve_chunks
from src.llm_client import call_llm
from src.answer_generator import generate_answer

test_questions = [
    "Why was I charged twice?",
    "How long does a refund take?",
    "Explain Python inheritance."
]

for question in test_questions:
    print(f"Question: {question}")
    retrieved_results = retrieve_chunks(question)
    answer = generate_answer(question, retrieved_results)
    print(f"Answer: {answer}")
    print("-" * 50)