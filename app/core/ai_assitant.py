import os
import openai
from app.config import settings

openai.api_key = settings.OPENAI_API_KEY

async def generate_question(user_input: str) -> str:
    """
    Use GPT to generate a clarifying or follow-up question based on user input.
    """
    prompt = (
        "You are a helpful insurance assistant. "
        "The user said: '{}'. "
        "If this does not answer the question clearly, generate a clear and concise "
        "follow-up question to clarify or gather more information."
    ).format(user_input)

    try:
        response = await openai.ChatCompletion.acreate(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an insurance assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=50,
            temperature=0.7,
        )
        answer = response.choices[0].message.content.strip()
        return answer
    except Exception as e:
        # Log error, fallback to generic question
        print(f"OpenAI API error: {e}")
        return "Could you please clarify your response?"

