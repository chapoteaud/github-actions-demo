from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel
import uvicorn
# load_dotenv()
import os

OPENAI_API_KEY = os.environ['OPENAI_API_KEY']


client = OpenAI(api_key=OPENAI_API_KEY)
app = FastAPI()

class Body(BaseModel):
    text: str


@app.get('/')
def welcome():
    return {"message": "LLMOps Course"}


@app.post('/response')
def generate(body: Body):
    prompt = body.text

    message = client.responses.create(
        model='gpt-4.1',
        input=f'{prompt}'
    )

    return {"message": f"{message.output_text}"}



if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=80)