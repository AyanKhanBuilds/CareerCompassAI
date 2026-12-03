# services/interview_engine.py
from google import genai

def generate_ai_feedback(question, answer, api_key):
    """
    Sends the user's interview answer to Gemini and returns a critique using the updated SDK.
    """
    try:
        # 1. Initialize the new Client with your API key
        client = genai.Client(api_key=api_key)
        
        # 2. Write the exact instructions for the AI
        prompt = f"""
        You are a strict but fair Senior Technical Interviewer.
        I am a student practicing my interview skills.
        
        Question asked: {question}
        My Answer: {answer}
        
        Provide a short, constructive critique of my answer. Tell me what I did well and what I missed. 
        Give me a score out of 10. Keep your response under 4 sentences.
        """
        
        # 3. Generate content using the new client syntax and an updated model version
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=prompt
        )
        
        return {
            "status": "Success",
            "feedback": response.text
        }
        
    except Exception as e:
        return {
            "status": "Error",
            "message": f"AI Connection Error: {str(e)}"
        }