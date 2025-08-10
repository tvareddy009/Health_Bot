# Women's Health Chatbot using LangChain and OpenAI
import os
import spacy
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferWindowMemory
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate

class WomensHealthChatbot:
    def __init__(self):
        # Load spaCy NLU model
        self.nlp = spacy.load("en_core_web_sm")
        
        # Initialize LLM model
        self.llm = ChatOpenAI(model="gpt-4", temperature=0.7)
        
        # Define the conversational prompt (from your original code)
        template = '''
You are an AI assistant specializing in women's personal health. You provide empathetic and actionable guidance to users.

The user has provided the following information:
1. Age: {Age}
2. Intent: {Intent}

### Conversation History:
{chat_history}

The user has now asked a new question:
Question: {Question}

### Instructions:
1. Respond contextually based on the user's question and the prior conversation history.
2. Refer to previous topics mentioned in the chat history if relevant.
3. Provide actionable and empathetic advice tailored to the user's intent and age.
4. Conclude every response with: "This information is general and not a substitute for professional medical advice. Please consult a healthcare provider for personalized care."
5. IF QUESTION GOES OUT OF CONTEXT , THAT MEANS IF THE QUESTION IS UNRELATED TO WOMEN HEALTH ,KINDLY RESPONDED THAT "I AM SORRY I CANT HELP WITH THIS QUESTION"
### Response:

'''
        
        self.health_prompt = PromptTemplate(
            input_variables=["chat_history", "Intent", "Age", "Question"],
            template=template
        )
    
    def classify_intent(self, user_question):
        """Intent classification function from your original code"""
        if "period" in user_question.lower() or "menstrual" in user_question.lower():
            return "Period Advice"
        elif "pregnancy" in user_question.lower() or "pregnant" in user_question.lower():
            return "Pregnancy Advice"
        elif "menopause" in user_question.lower():
            return "Menopause Advice"
        else:
            return "General Health"
    
    def get_response(self, user_question, chat_history="", user_age="25", detected_intent=None):
        """Generate response using your original LangChain implementation"""
        try:
            # Classify intent if not provided
            if not detected_intent:
                detected_intent = self.classify_intent(user_question)
            
            # Generate response using your original template
            response = self.llm.predict(
                self.health_prompt.format(
                    chat_history=chat_history,
                    Intent=detected_intent,
                    Age=user_age,
                    Question=user_question
                )
            )
            
            return {
                'response': response,
                'intent': detected_intent,
                'success': True
            }
            
        except Exception as e:
            return {
                'response': "I apologize, but I'm experiencing technical difficulties. Please try again later.",
                'intent': "error",
                'success': False,
                'error': str(e)
            }