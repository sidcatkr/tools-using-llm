import openai
import textwrap
import dotenv
import os

dotenv.load_dotenv() #dotenv 파일 로드
key = os.environ.get("API_KEY") #API_KEY 변수 지정

client = openai.OpenAI(
    api_key=key,
    base_url=(
        "https://chatapi.akash.network/api/v1"
    )
)

response = client.chat.completions.create(
    model="gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": "gpt-oss-120b, which is you, has three reasoning modes: {Reasoning: high, Reasoning: medium, Reasoning: low}. analyze the user input and automatically select best reasoning mode, and respond like this: 'Suggested Reasoning Mode: {Reasoning Mode}'. no other response required."
        },
        {
            "role": "user",
            "content": "write code to provide openai api to website"
        }
    ],
)

print(textwrap.fill(
    response.choices[0].message.content,
    50
))