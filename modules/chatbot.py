from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from config import Config


class DocumentChatbot:

    def __init__(self):

        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=0.2
        )

        self.prompt = ChatPromptTemplate.from_template(
            """
You are an AI Compliance Assistant.

Answer the user's question ONLY using the uploaded document.

If the answer is not present, say:
"I couldn't find that information in the uploaded document."

Document:
{text}

Question:
{question}
"""
        )

    def ask(self, text, question):

        chain = self.prompt | self.llm

        response = chain.invoke({

            "text": text[:12000],   # Limit to avoid huge prompts
            "question": question

        })

        return response.content