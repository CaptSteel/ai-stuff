import json
from ollama import chat, generate
from pathlib import Path
from PyPDF2 import PdfReader

def sample_llm_call(*args):
    return args


def read_doc(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(file_path)

    if path.suffix.lower() == ".pdf":
        reader = PdfReader(file_path)
        text = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
        return "\n".join(text)

    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()


def data_extractor(file_data:str):
    # LLM call 
    # pass in - file_data
    # pass in - prompt

    prompt:str = f"""
    Extract required details from document in this format. Give me no additional details.
    Assume/Infer missing data based on existing data. Dont create non-factual information.

    Passenger Name: <data here>
    Airline Name: <data here>
    Flight Date: <data here>
    Booking Date: <data here>
    PNR Number: <data here>
    Depature From: <data here>
    Arrival At: <data here>
    Departure Airport: <data here>
    Arrival Airport: <data here>

    Document data for extracting information is as follows:
    {file_data}
    """

    llm_response = generate_with_model(prompt)
    return llm_response

def verify_extracted_data(extracted_llm_data:str, file_data:str):
    # LLM call 
    # pass in - file_data, extracted_llm_data
    # pass in - prompt

    prompt:str = f"""
    Your job to verify information provided aginst the supporting document.
    If there is a match, return decision as VERIFICATION PASSED
    If mismatch return decision as VERIFICATION FAILED:
    DECISION : <your decision>
    REASON : <your reason for rejection in one line>

    [INFORMANTION]
    {extracted_llm_data}

    [SUPPORTING DOCUMENT]
    {file_data}
    """

    llm_response = generate_with_model(prompt)
    return llm_response

def validate_passenger_data(extracted_data:str, api_data):
    # LLM call
    # pass in - extracted_data, api_data
    # pass in - prompt

    prompt:str = f"""
    Your job to verify passenger information present in a document
    against passenger information stored in the API endpoint.
    All present passenger details must have an exact match.

    If there is a match, return decision as GREEN LIGHT FOR BOARDING PASS
    If mismatch, return decision as NO GO FOR BOARDING PASS

    DECISION : <your decision>
    REASON : <your reason in one line>

    [DOCUMENT INFORMATION]
    {extracted_data}

    [API DATA]
    {api_data}
    """

    llm_response = generate_with_model(prompt)
    return llm_response

def load_system_info(json_file_path:str):
    with open(json_file_path, "r") as file:
        api_source = json.load(file)
    return api_source


def chat_with_model(model: str, prompt: str, system: str | None = None) -> str:
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = chat(
        model=model,
        messages=messages,
    )
    return response["message"]["content"]


def generate_with_model(prompt: str, model: str = "deepseek-r1:8b") -> str:
    response = generate(
        model=model,
        prompt=prompt,
    )
    print(response)
    return response["response"]
