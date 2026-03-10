from transformers import pipeline

# Load AI chatbot model
chatbot = pipeline("text-generation", model="microsoft/DialoGPT-medium")

print("AI Chatbot (type 'quit' to stop)\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        break
    
    response = chatbot(user_input, max_length=50, num_return_sequences=1)
    print("Bot:", response[0]['generated_text'])
