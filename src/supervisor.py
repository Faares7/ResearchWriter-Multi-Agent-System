from checkpointer import Checkpointer
from agents.researcher import Researcher
from agents.writer import Writer

class Supervisor:
    def __init__(self):
        self.memory = Checkpointer()
        self.researcher = Researcher(self.memory)
        self.writer = Writer(self.memory)

    def run(self, topic: str, max_iterations=3):
        iteration = 0
        success = False

        while iteration < max_iterations:
            iteration += 1
            print(f"\n[Supervisor] Iteration {iteration}")

            # Check for notes of current topic
            topic_notes = [n for n in self.memory.get("researcher_notes", []) if n["topic"] == topic]

            if not topic_notes:
                print(f"[Supervisor] No research notes for topic '{topic}', running Researcher...")
                self.researcher.research(topic)
            else:
                print(f"[Supervisor] Research notes found for topic '{topic}', running Writer...")
                paragraph = self.writer.write(topic)

                # Conditional Edge: loop if paragraph is too short
                if paragraph and len(paragraph.split()) < 50:
                    print("[Supervisor] Paragraph too short, triggering Researcher again...")
                    self.researcher.research(topic)
                else:
                    print("[Supervisor] Paragraph is sufficient, ending workflow.")
                    success = True
                    break

        # Save log of run
        self.memory.append_run_log(topic, success)

        print("\n[Supervisor] Final memory contents:")
        print(self.memory.memory)
