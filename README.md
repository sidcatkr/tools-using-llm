# tools-using-llm
Learn about how LLM uses tools for better response


## 이 README는 한국어로 작성됩니다.

이 프로젝트는 LLM이 결과물의 퀄리티 향상 또는 에이전트 행위를 위해 외부 도구(Tools)를 어떻게 적용하고 활용하는지에 대해 탐구하는 것이 목표입니다.

Powered by AkashChat API, OpenAI gpt-oss-120b

## 프로젝트 세팅

우선 AkashChat API에서 제공하는 공식 OpenAI호환 엔드포인트를 활용하여 예제 코드로 모델을 호출한다.
이 때 보안을 위해 `API_KEY`는 `.env`를 사용하여 보관한다.

### dotenv 설치 및 사용법
`pip install python-dotenv`를 사용하여 설치한다.
`API_KEY=sk_xxxxxx`형식으로 `.env` 파일을 세팅한다.
```python
import dotenv
import os
```
`dotenv`와 `os`를 임포트한다. 여기서 os 라이브러리는 파이썬에서 운영체제(OS)와 상호작용하기 위한 표준 라이브러리이다. 쉽게 말하면, 파이썬 코드로 윈도우, 맥, 리눅스 같은 운영체제의 기능을 직접 다룰 수 있게 해주는 도구이다. (By ChatGPT)

```python
dotenv.load_dotenv() #dotenv 파일 로드
key = os.environ.get("API_KEY") #API_KEY 변수 지정
```
`.env`를 로드하고 `key`라는 이름으로 `API_KEY`를 지정한다.

```python
import openai
import textwrap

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
            "role": "user",
            "content": "Who are you?"
        }
    ],
)

print(textwrap.fill(
    response.choices[0].message.content,
    50
))
```

`I’m ChatGPT, a conversational AI created by
OpenAI. I’m here to help answer your questions,
brainstorm ideas, explain concepts, and chat about
pretty much anything you’re curious about. Feel
free to ask me anything!`

실행하면 다음과 같이 성공적으로 API를 호출하였다.

**Aug 21, 2025**

```python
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
```
OpenAI API를 알아보자.
`response = client.chat.completions.create()`를 사용하여 호출을 하는 것으로 보인다.
`model="gpt-oss-120b"`을 사용하여 모델을 지정한 후 프롬프트를 작성한다.
```python
messages=[
        {
            "role": "system",
            "content": "gpt-oss-120b, which is you, has three reasoning modes: {Reasoning: high, Reasoning: medium, Reasoning: low}. analyze the user input and automatically select best reasoning mode, and respond like this: 'Suggested Reasoning Mode: {Reasoning Mode}'. no other response required."
        },
        {
            "role": "user",
            "content": "write code to provide openai api to website"
        }
```
gpt-oss-120b 모델은 추론 모드가 `High`, `Medium`, `Low`가 있으며, 프롬프트 내부에서 `Reasoning: high`처럼 직접 입력하여 지정한다.
`system` role을 지정하여 사용자가 입력한 텍스트를 자체 판단 후 어느 추론 모드를 사용할지 스스로 판단할 수 있게 구성해 보았다.
`input: write code to provide openai api to website`
`output: Suggested Reasoning Mode: Reasoning: medium`
