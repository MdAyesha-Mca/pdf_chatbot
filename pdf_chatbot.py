import PyPDF2
from groq import Groq

client = Groq(api_key="your-groq-key-here")

def read_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in list(reader.pages)[:3]:
            text += page.extract_text()
    return text

def chat_with_pdf(pdf_text, question):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": f"Answer questions based on this document:\n{pdf_text}"},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

pdf_path = "document.pdf"
pdf_text = read_pdf(pdf_path)
print("PDF loaded! Ask your questions.\n")

while True:
    question = input("You: ")
    if question.lower() == "quit":
        break
    answer = chat_with_pdf(pdf_text, question)
    print(f"Bot: {answer}\n")
