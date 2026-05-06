from fastapi import FastAPI
import requests
import os
from groq import Groq          
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware 

load_dotenv()

app = FastAPI()  
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)     
API_KEY = os.getenv("DATA_GOV_API_KEY")
DATASETS = {
    "gst": "https://api.data.gov.in/resource/14613c4e-5ab0-4705-b440-e4e49ae345de",
    "wellness": "https://api.data.gov.in/resource/8eede3a2-1652-49eb-bd7f-48ae3ea7a11e",
    "jobs": "https://api.data.gov.in/resource/962430b1-e80f-4aa2-9915-41072bcd9342",
    "wpi": "https://api.data.gov.in/resource/239ac3d0-f08d-40d0-b03c-9b7a426a62d5"
}

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.get("/")
def home():
    return {"message": "Server is running"}

    
@app.get("/gst")
def get_gst():
    try:
        params = {
            "api-key": API_KEY,
            "format": "json",
            "limit": 3
        }

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            DATASETS["gst"],
            params=params,
            headers=headers,
            timeout=30
        )

        print("STATUS:", response.status_code)

        return response.json()

    except Exception as e:
        return {"error": str(e)}


@app.get("/ask")
def ask_question(question: str, dataset: str):
    try:
        url = DATASETS.get(dataset)

        if not url:
            return {"error": "Invalid dataset"}

        params = {
            "api-key": API_KEY,
            "format": "json",
            "limit": 3
        }

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=30
        )

        print("STATUS:", response.status_code)
        print("TEXT:", response.text[:300])

        if response.status_code != 200:
            return {"error": f"API failed with status {response.status_code}"}

        try:
            json_data = response.json()
        except Exception:
            return {"error": "Dataset API did not return valid JSON"}

        data = json_data.get("records", [])[:2]

        prompt = f"""
        You are a data analyst.

        Answer clearly in simple English.
        Do not show JSON.

        Dataset:
        {data}

        Question:
        {question}
        """

        chat = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        return {"answer": chat.choices[0].message.content}

    except Exception as e:
        return {"error": str(e)}
    











    