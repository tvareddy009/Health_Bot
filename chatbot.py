import re
import random
import logging
from typing import Dict, List, Any

class WomensHealthChatbot:
    """Women's Health Chatbot with rule-based pattern matching"""
    
    def __init__(self):
        self.patterns = self._initialize_patterns()
        self.disclaimer_triggers = [
            'pain', 'bleeding', 'infection', 'emergency', 'severe', 'serious',
            'abnormal', 'urgent', 'worried', 'concerned', 'help', 'doctor'
        ]
        
    def _initialize_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Initialize health topic patterns and responses"""
        return {
            'menstrual_health': {
                'keywords': [
                    'period', 'menstruation', 'menstrual', 'cycle', 'cramps',
                    'irregular', 'heavy bleeding', 'light period', 'missed period',
                    'pms', 'pmdd', 'flow', 'spotting'
                ],
                'responses': [
                    "Menstrual health is important for overall well-being. A typical cycle is 21-35 days. "
                    "Irregular periods can be caused by stress, weight changes, hormonal imbalances, or medical conditions.",
                    
                    "Menstrual cramps are common but severe pain isn't normal. Heat therapy, gentle exercise, "
                    "and over-the-counter pain relievers can help. If pain is severe, consult a healthcare provider.",
                    
                    "Heavy bleeding (changing pad/tampon every hour) or periods lasting more than 7 days "
                    "should be evaluated by a healthcare professional.",
                    
                    "Tracking your cycle can help identify patterns. Note flow, duration, symptoms, and mood changes. "
                    "Apps or a simple calendar work well for tracking."
                ],
                'follow_up': [
                    "Would you like information about menstrual products, cycle tracking, or pain management?",
                    "Are you experiencing any specific concerns with your menstrual cycle?",
                    "Do you have questions about what's considered normal for menstrual health?"
                ]
            },
            
            'pregnancy': {
                'keywords': [
                    'pregnant', 'pregnancy', 'conception', 'fertility', 'ovulation',
                    'morning sickness', 'nausea', 'prenatal', 'trimester', 'baby',
                    'expecting', 'trying to conceive', 'ttc', 'implantation'
                ],
                'responses': [
                    "Pregnancy brings many changes to your body. Common early signs include missed periods, "
                    "nausea, breast tenderness, and fatigue. A home pregnancy test can confirm pregnancy.",
                    
                    "Prenatal care is crucial for both mother and baby's health. This includes regular check-ups, "
                    "proper nutrition, prenatal vitamins, and avoiding harmful substances.",
                    
                    "Fertility awareness involves understanding your menstrual cycle and ovulation. "
                    "Ovulation typically occurs mid-cycle, and tracking basal body temperature or using "
                    "ovulation predictor kits can help identify fertile days.",
                    
                    "If you're trying to conceive, maintain a healthy lifestyle with good nutrition, "
                    "regular exercise, stress management, and avoid smoking and excessive alcohol."
                ],
                'follow_up': [
                    "Are you trying to conceive or have questions about pregnancy symptoms?",
                    "Would you like information about prenatal care or fertility tracking?",
                    "Do you have questions about pregnancy planning or early pregnancy signs?"
                ]
            },
            
            'reproductive_health': {
                'keywords': [
                    'discharge', 'infection', 'yeast infection', 'uti', 'burning',
                    'itching', 'bacterial vaginosis', 'std', 'sti', 'pelvic pain',
                    'vaginal health', 'ph balance', 'odor'
                ],
                'responses': [
                    "Vaginal health involves maintaining proper pH balance and good hygiene. "
                    "Normal discharge varies throughout your cycle - clear and stretchy around ovulation, "
                    "thicker before periods.",
                    
                    "Changes in discharge color, odor, or consistency may indicate an infection. "
                    "Yeast infections cause thick, white discharge with itching. Bacterial vaginosis "
                    "causes gray discharge with fishy odor.",
                    
                    "UTIs cause burning during urination, frequent urination, and pelvic pain. "
                    "Drinking water, urinating after sex, and proper hygiene can help prevent UTIs.",
                    
                    "STI prevention includes using barrier protection, regular testing, and open "
                    "communication with partners about sexual health history."
                ],
                'follow_up': [
                    "Are you experiencing any specific symptoms that concern you?",
                    "Would you like information about maintaining vaginal health?",
                    "Do you have questions about when to see a healthcare provider?"
                ]
            },
            
            'contraception': {
                'keywords': [
                    'birth control', 'contraception', 'condom', 'pill', 'iud',
                    'implant', 'patch', 'ring', 'shot', 'depo', 'plan b',
                    'emergency contraception', 'family planning'
                ],
                'responses': [
                    "There are many contraceptive options available. Hormonal methods include pills, "
                    "patches, rings, shots, and implants. Barrier methods include condoms and diaphragms. "
                    "Long-acting methods include IUDs and implants.",
                    
                    "Emergency contraception (Plan B) is most effective within 72 hours of unprotected sex "
                    "but can work up to 120 hours. It's available over-the-counter without age restrictions.",
                    
                    "Consider factors like effectiveness, side effects, convenience, and personal preferences "
                    "when choosing contraception. Some methods also protect against STIs.",
                    
                    "Discuss contraceptive options with a healthcare provider who can help you choose "
                    "the best method based on your health history and lifestyle."
                ],
                'follow_up': [
                    "Are you looking for information about specific contraceptive methods?",
                    "Do you have questions about effectiveness or side effects?",
                    "Would you like guidance on discussing options with a healthcare provider?"
                ]
            },
            
            'breast_health': {
                'keywords': [
                    'breast', 'mammogram', 'lump', 'self exam', 'breast cancer',
                    'tender breasts', 'breast pain', 'nipple discharge', 'bra'
                ],
                'responses': [
                    "Breast self-examination helps you become familiar with how your breasts normally "
                    "look and feel. Perform monthly self-exams a few days after your period ends.",
                    
                    "Normal breast changes include tenderness before periods, changes in size throughout "
                    "your cycle, and gradual changes with age. Most breast lumps are benign.",
                    
                    "Mammograms are recommended starting at age 40-50 depending on risk factors. "
                    "They can detect cancers before they can be felt during examination.",
                    
                    "See a healthcare provider for any new lumps, changes in breast shape, "
                    "nipple discharge, or persistent breast pain."
                ],
                'follow_up': [
                    "Would you like instructions for breast self-examination?",
                    "Do you have questions about mammogram screening guidelines?",
                    "Are you experiencing any breast changes that concern you?"
                ]
            },
            
            'menopause': {
                'keywords': [
                    'menopause', 'perimenopause', 'hot flashes', 'hormone therapy',
                    'hrt', 'night sweats', 'mood changes', 'vaginal dryness',
                    'bone health', 'osteoporosis'
                ],
                'responses': [
                    "Menopause typically occurs around age 51 when periods stop permanently. "
                    "Perimenopause is the transition period with irregular periods and symptoms.",
                    
                    "Common menopause symptoms include hot flashes, night sweats, mood changes, "
                    "vaginal dryness, and sleep disturbances. These are caused by declining estrogen.",
                    
                    "Treatment options include hormone therapy, non-hormonal medications, "
                    "lifestyle changes, and alternative therapies. Each has benefits and risks.",
                    
                    "Maintain bone health with calcium, vitamin D, weight-bearing exercise, "
                    "and avoiding smoking. Bone density screening may be recommended."
                ],
                'follow_up': [
                    "Are you experiencing symptoms that might be related to perimenopause or menopause?",
                    "Would you like information about managing specific symptoms?",
                    "Do you have questions about hormone therapy or other treatments?"
                ]
            },
            
            'general_wellness': {
                'keywords': [
                    'healthy lifestyle', 'diet', 'exercise', 'stress', 'sleep',
                    'vitamins', 'nutrition', 'weight', 'mental health', 'wellness'
                ],
                'responses': [
                    "Women's health involves physical, mental, and emotional well-being. "
                    "Regular exercise, balanced nutrition, adequate sleep, and stress management are foundational.",
                    
                    "Important nutrients for women include iron, calcium, vitamin D, folate, "
                    "and omega-3 fatty acids. A varied diet usually provides these nutrients.",
                    
                    "Regular health screenings include annual gynecologic exams, mammograms, "
                    "bone density tests, and cardiovascular screenings based on age and risk factors.",
                    
                    "Mental health is equally important. Don't hesitate to seek support for "
                    "anxiety, depression, or other mental health concerns."
                ],
                'follow_up': [
                    "Are you interested in information about specific aspects of women's wellness?",
                    "Do you have questions about nutrition or exercise recommendations?",
                    "Would you like guidance on health screening schedules?"
                ]
            }
        }
    
    def get_response(self, user_input: str) -> Dict[str, Any]:
        """Get chatbot response based on user input"""
        user_input_lower = user_input.lower()
        
        # Handle greetings
        if any(greeting in user_input_lower for greeting in ['hello', 'hi', 'hey', 'good morning', 'good afternoon']):
            return {
                'message': "Hello! I'm your women's health assistant. I'm here to provide educational information about women's health topics. How can I help you today?",
                'category': 'greeting',
                'disclaimer': False
            }
        
        # Handle thanks
        if any(thanks in user_input_lower for thanks in ['thank', 'thanks']):
            return {
                'message': "You're welcome! Remember, I provide educational information only. Always consult with healthcare professionals for medical advice and treatment. Is there anything else I can help you with?",
                'category': 'thanks',
                'disclaimer': True
            }
        
        # Find matching category
        best_match = None
        max_matches = 0
        
        for category, data in self.patterns.items():
            matches = sum(1 for keyword in data['keywords'] if keyword in user_input_lower)
            if matches > max_matches:
                max_matches = matches
                best_match = category
        
        if best_match and max_matches > 0:
            category_data = self.patterns[best_match]
            response = random.choice(category_data['responses'])
            follow_up = random.choice(category_data['follow_up'])
            
            # Add disclaimer if sensitive topics are mentioned
            needs_disclaimer = any(trigger in user_input_lower for trigger in self.disclaimer_triggers)
            
            full_response = f"{response}\n\n{follow_up}"
            
            if needs_disclaimer:
                full_response += "\n\n⚠️ Important: This information is for educational purposes only. Please consult a healthcare provider for personalized medical advice, especially if you're experiencing concerning symptoms."
            
            return {
                'message': full_response,
                'category': best_match,
                'disclaimer': needs_disclaimer
            }
        
        # Default response for unmatched input
        return {
            'message': "I'm here to help with women's health questions. I can provide information about menstrual health, pregnancy, reproductive health, contraception, breast health, menopause, and general wellness. What specific topic would you like to learn about?\n\n⚠️ Remember: I provide educational information only. Always consult healthcare professionals for medical diagnosis and treatment.",
            'category': 'general',
            'disclaimer': True
        }
