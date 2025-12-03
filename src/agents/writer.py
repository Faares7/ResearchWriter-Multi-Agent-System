from ollama_client import run_model
from checkpointer import Checkpointer

class Writer:
    def __init__(self, checkpointer: Checkpointer):
        self.memory = checkpointer

    def write(self, topic: str):
        # Filter research notes for the current topic
        all_notes = self.memory.get("researcher_notes", [])
        topic_notes = [n["notes"] for n in all_notes if n["topic"] == topic]

        if not topic_notes:
            print(f"[Writer] No notes found for topic '{topic}'.")
            return None

        # Use latest notes for writing
        latest_notes = topic_notes[-1]
        prompt = f"Write a coherent paragraph based on these notes:\n{latest_notes}"
        paragraph = run_model(prompt)
        # Append paragraph with topic
        self.memory.append("writer_outputs", {"topic": topic, "paragraph": paragraph})
        print(f"[Writer] Paragraph appended to memory for topic '{topic}'.")
        return paragraph
