def get_chatbot_response(user_msg):
    msg = user_msg.lower()

    # Greetings
    if "hello" in msg or "hi" in msg:
        return "Hello! How can I assist you today?"
    
    if "good morning" in msg:
        return "Good morning! Hope your day starts wonderfully 😊"
    
    if "good evening" in msg:
        return "Good evening! How can I help you?"
    
    if "good night" in msg:
        return "Good night! Take care and rest well 😴"

    # How are you
    if "how are you" in msg:
        return "I'm doing great! Thanks for asking. How can I support you today?"

    # Help
    if "help" in msg:
        return "Sure! Tell me what you need help with."

    # Default reply
    return "I'm still learning more responses. Try asking something different!"
