def answer_question(question):
    return f"Answer: {question}"

def summarize_text(text):
    words = text.split()
    return "Summary: " + " ".join(words[:20]) + "..."

def generate_story(topic):
    return f"Once upon a time, there was {topic}. It became a wonderful adventure with a happy ending."