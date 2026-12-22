def show_topics(topics):
    for topic in topics:
        print(topic)

show_topics(["Python", "APIs", "RAG"])

print("\n")

def show_config(**settings):
    print(settings)

show_config(model="example-model", temperature=0.2)