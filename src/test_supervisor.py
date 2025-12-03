from supervisor import Supervisor

if __name__ == "__main__":
    topic = input("Enter the research topic: ")
    sup = Supervisor()
    sup.run(topic)
