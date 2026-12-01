
from backend.llm import client, MODEL


def test_groq_connection():
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": "Reply with exactly: Code Factory connection successful"
            }
        ],
        max_tokens=50,
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    test_groq_connection()
