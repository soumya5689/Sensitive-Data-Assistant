from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from config import Config


class ComplianceAssistant:

    def __init__(self):

        self.llm = ChatGoogleGenerativeAI(
            model=Config.GEMINI_MODEL,
            google_api_key=Config.GOOGLE_API_KEY,
            temperature=0.2
        )

        self.prompt = ChatPromptTemplate.from_template("""
You are a Senior Cyber Security Compliance Officer.

Analyze the uploaded document.

Detected Sensitive Information:
{detections}

Risk Level:
{risk}

Document:
{text}

Generate a report with the following sections:

## Executive Summary

## Sensitive Data Found

## Compliance Risks

## Recommendations

Use bullet points.

Maximum 250 words.

Professional language only.
""")

    def generate(self, text, detections, risk):

        chain = self.prompt | self.llm

        response = chain.invoke({

            "text": text[:10000],

            "detections": detections,

            "risk": risk

        })

        return response.content