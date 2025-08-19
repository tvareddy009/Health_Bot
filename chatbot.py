# Women's Health Chatbot using LangChain and OpenAI
import os
import spacy
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate

class WomensHealthChatbot:
    def __init__(self):
        # Load spaCy NLU model
        self.nlp = spacy.load("en_core_web_sm")
        
        # Initialize LLM model
        self.llm = ChatOpenAI(model="gpt-4", temperature=0.7)
        
        # Initialize conversation memory
        self.memory = ConversationBufferMemory(return_messages=True)
        
        # Define the conversational prompt with memory
        template = """You are an AI assistant specializing in women's personal health. You provide empathetic and actionable guidance to users.

Current conversation:
{history}

User's current question/message: {input}

### Instructions:
1. Respond contextually based on the user's question and the prior conversation history.
2. If this is the first message and they provide age + health concern, remember both for future responses.
3. Refer to previous topics mentioned in the chat history if relevant.
4. Provide actionable and empathetic advice tailored to their health concerns and age.
5. Conclude every response with: "This information is general and not a substitute for professional medical advice. Please consult a healthcare provider for personalized care."
6. If the question is unrelated to women's health, kindly respond: "I'm sorry, I can't help with this question."

Response:"""
        
        self.health_prompt = PromptTemplate(
            input_variables=["history", "input"],
            template=template
        )
        
        # Create conversation chain with memory
        self.conversation = ConversationChain(
            llm=self.llm,
            memory=self.memory,
            prompt=self.health_prompt,
            verbose=True
        )
    
    def classify_intent(self, user_question):
        """Intent classification function from your original code"""
        user_question_lower = user_question.lower()
        if any(word in user_question_lower for word in ["period", "menstrual", "cycle", "pms"]):
            return "Period Advice"
        elif any(word in user_question_lower for word in ["pregnancy", "pregnant", "conception", "baby"]):
            return "Pregnancy Advice"
        elif any(word in user_question_lower for word in ["menopause", "hot flash", "hormone"]):
            return "Menopause Advice"
        else:
            return "General Health"
    
    def extract_age(self, user_message):
        """Extract age from user message"""
        doc = self.nlp(user_message)
        
        # Look for age patterns
        import re
        age_patterns = [
            r"i'?m (\d+)",
            r"age (\d+)",
            r"(\d+) years? old",
            r"(\d+) year old"
        ]
        
        for pattern in age_patterns:
            match = re.search(pattern, user_message.lower())
            if match:
                age = int(match.group(1))
                if 10 <= age <= 100:  # Reasonable age range
                    return str(age)
        
        return None
    
    def get_response(self, user_question, session_data=None):
        """Generate response using LangChain conversational memory"""
        try:
            # Extract age if provided
            age = self.extract_age(user_question)
            if age and session_data is not None:
                session_data['user_age'] = age
            
            # Classify intent
            detected_intent = self.classify_intent(user_question)
            
            # If user provided age and concern together, format it nicely for context
            if age:
                context_message = f"[User is {age} years old - Intent: {detected_intent}]\n{user_question}"
            else:
                context_message = f"[Intent: {detected_intent}]\n{user_question}"
            
            # Generate response using conversation chain with memory
            response = self.conversation.predict(input=context_message)
            
            return {
                'response': response,
                'intent': detected_intent,
                'success': True,
                'age': age
            }
            
        except Exception as e:
            return {
                'response': "I apologize, but I'm experiencing technical difficulties. Please try again later.",
                'intent': "error",
                'success': False,
                'error': str(e)
            }
    
    def clear_memory(self):
        """Clear conversation memory for new chat"""
        self.memory.clear()