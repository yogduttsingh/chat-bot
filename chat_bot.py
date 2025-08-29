import google.generativeai as genai
import re
import datetime
import math

API_KEY = "AIzaSyCXrPlENpg6s0pQ_KCXVycpdU9mTsd-a3A"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")
chat = model.start_chat()

def detect_query_pattern(user_input):
    """Detect the pattern of user query using if-else and pattern matching"""
    input_lower = user_input.lower().strip()
    
    # Greeting patterns
    if re.match(r'^(hello|hi|hey|greetings|good morning|good afternoon|good evening)', input_lower):
        return "greeting"
    
    # Time/date queries
    elif re.match(r'.*(time|what time|current time|clock).*', input_lower):
        return "time"
    elif re.match(r'.*(date|today.*date|current date|what.*date).*', input_lower):
        return "date"
    elif re.match(r'.*(day|today.*day|what day).*', input_lower):
        return "day"
    
    # Math calculations
    elif re.search(r'(\d+\s*[\+\-\*\/]\s*\d+|\d+\s*plus\s*\d+|\d+\s*minus\s*\d+|\d+\s*times\s*\d+|\d+\s*divided by\s*\d+|calculate|math|add|subtract|multiply|divide)', input_lower):
        return "math"
    
    # Weather queries (placeholder)
    elif re.match(r'.*(weather|temperature|forecast|rain|sunny).*', input_lower):
        return "weather"
    
    # Goodbye patterns
    elif re.match(r'^(bye|goodbye|see you|exit|quit|stop)', input_lower):
        return "exit"
    
    # Help request
    elif re.match(r'.*(help|what can you do|capabilities).*', input_lower):
        return "help"
    
    # Default to Gemini for complex queries
    else:
        return "complex"

def handle_greeting():
    """Handle greeting responses"""
    current_hour = datetime.datetime.now().hour
    if 5 <= current_hour < 12:
        return "Good morning! How can I help you today?"
    elif 12 <= current_hour < 17:
        return "Good afternoon! How can I assist you?"
    elif 17 <= current_hour < 21:
        return "Good evening! What can I do for you?"
    else:
        return "Hello! How can I help you?"

def handle_time():
    """Handle time queries"""
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {current_time}"

def handle_date():
    """Handle date queries"""
    current_date = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {current_date}"

def handle_day():
    """Handle day queries"""
    current_day = datetime.datetime.now().strftime("%A")
    return f"Today is {current_day}"

def handle_math(user_input):
    """Handle simple math calculations"""
    try:
        # Extract numbers and operators
        if 'plus' in user_input or '+' in user_input:
            numbers = re.findall(r'\d+', user_input)
            if len(numbers) >= 2:
                result = sum(map(int, numbers))
                return f"The sum is {result}"
        
        elif 'minus' in user_input or '-' in user_input:
            numbers = re.findall(r'\d+', user_input)
            if len(numbers) >= 2:
                result = int(numbers[0]) - int(numbers[1])
                return f"The difference is {result}"
        
        elif 'times' in user_input or '*' in user_input:
            numbers = re.findall(r'\d+', user_input)
            if len(numbers) >= 2:
                result = int(numbers[0]) * int(numbers[1])
                return f"The product is {result}"
        
        elif 'divided by' in user_input or '/' in user_input:
            numbers = re.findall(r'\d+', user_input)
            if len(numbers) >= 2:
                if int(numbers[1]) != 0:
                    result = int(numbers[0]) / int(numbers[1])
                    return f"The quotient is {result:.2f}"
                else:
                    return "Cannot divide by zero!"
        
        # Handle direct arithmetic expressions
        elif re.search(r'[\+\-\*\/]', user_input):
            # Simple evaluation for basic arithmetic
            expression = re.sub(r'[^\d\+\-\*\/\.]', '', user_input)
            try:
                result = eval(expression)
                return f"The result is {result}"
            except:
                pass
        
    except Exception as e:
        pass
    
    return "I couldn't calculate that. Could you rephrase your math question?"

def handle_weather():
    """Handle weather queries (placeholder)"""
    return "I don't have access to real-time weather data, but I can help you find weather information online if you'd like!"

def handle_help():
    """Handle help requests"""
    return """I can help you with:
- Greetings and basic conversation
- Time and date information
- Simple math calculations
- Answering general questions (using Gemini AI)
- And much more!

Just ask me anything!"""

print("Chat with Smart Bot! Type 'exit' to quit.")
print("I can handle greetings, time/date, math, and more!")
while True:
    user_input = input("You: ")
    
    if user_input.lower() == 'exit':
        print("Goodbye! Have a great day!")
        break
    
    # Detect the pattern of the query
    pattern = detect_query_pattern(user_input)
    
    # Handle the query based on pattern
    if pattern == "greeting":
        response = handle_greeting()
        print("Bot: ", response)
    
    elif pattern == "time":
        response = handle_time()
        print("Bot: ", response)
    
    elif pattern == "date":
        response = handle_date()
        print("Bot: ", response)
    
    elif pattern == "day":
        response = handle_day()
        print("Bot: ", response)
    
    elif pattern == "math":
        response = handle_math(user_input)
        print("Bot: ", response)
    
    elif pattern == "weather":
        response = handle_weather()
        print("Bot: ", response)
    
    elif pattern == "help":
        response = handle_help()
        print("Bot: ", response)
    
    elif pattern == "exit":
        print("Bot: Goodbye! Have a great day!")
        break
    
    else:
        # Use Gemini for complex queries
        try:
            response = chat.send_message(user_input)
            print("Gemini: ", response.text)
        except Exception as e:
            print("Bot: I'm having trouble connecting to the AI service. Please try again later.")
