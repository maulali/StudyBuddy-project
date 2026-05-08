from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()

model = init_chat_model('llama-3.1-8b-instant',model_provider='groq')


def summarizer(text):
    prompt = f"""
    Summarize these study notes.

    Rules:
    - Give 5 to 7 points
    - Each point must be on a new line
    - Use numbered format like:
    1.
    2.
    3.

    Notes:
    {text}
    """

    response = model.invoke(prompt)
    return response.content
 
 
 
def askai(text):
    prompt = f"""
    If the user prompt is a simple arithmetic calculation (like 6+6, 10*5, 12/3), 
    then just give the final numeric answer directly without code explanation.

    If the user prompt is a coding-related question (like HTML, CSS, JS, Python, Django, etc.), 
    then answer properly line by line, using new lines for each line of code.

    User prompt: {text}
    """

    response = model.invoke(prompt)
    return response.content



# it is new def 

def newChatbot(text):
    
    prompt = f"""
        You are a helpful assistent
        
    questions: {text}
    
    
    """
    
    response = model.invoke(prompt)
    
    return response.content
     