from ollama_client import run_model
from checkpointer import Checkpointer

class Researcher:
    def __init__(self, checkpointer: Checkpointer):
        self.memory = checkpointer

    def research(self, topic: str):
        prompt = f"Generate 5 key research points about: {topic}"
        notes = run_model(prompt)
        # Append notes with topic
        self.memory.append("researcher_notes", {"topic": topic, "notes": notes})
        print(f"[Researcher] Notes appended to memory for topic '{topic}'.")
        return notes
