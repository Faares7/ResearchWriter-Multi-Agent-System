# ollama_client.py
import ollama

# Model to use (Mistral)
MODEL = "mistral:latest"  # make sure this model is pulled locally

def run_model(prompt: str) -> str:
    """
    Runs a prompt through the Ollama Mistral model and returns the response.
    
    Args:
        prompt (str): The input prompt to the model.
    
    Returns:
        str: The model's output as text.
    """
    try:
        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
        return response['message']['content']
    except Exception as e:
        print(f"[Ollama Client] Error: {e}")
        return ""
