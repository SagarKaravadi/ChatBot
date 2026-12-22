
from backend.chat_history import ChatHistory

# Create an object
history = ChatHistory()

# Add user question
history.add_user_message(
    "What is supervised learning?"
)

# Add chatbot answer
history.add_assistant_message(
    "Supervised learning uses labelled data."
)

# Add follow-up question
history.add_user_message(
    "Give me an example."
)

# Display history
print("Chat History:")
print(history.get_history())

# Display message count
print("Total messages:", len(history.get_history()))

# Clear history
history.clear_history()

print("After clearing:", history.get_history())
