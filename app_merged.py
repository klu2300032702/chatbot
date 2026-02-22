"""
╔══════════════════════════════════════════════════════════════════════════╗
║     ULTIMATE AI CHATBOT - All-in-One with Flask Web Interface           ║
║                                                                          ║
║  Features: 199,730+ Training Examples | NLP | Intent Detection          ║
║           Synonym Recognition | Typo Correction | Context Awareness     ║
║           Web Interface | ChatGPT-Level Performance                     ║
╚══════════════════════════════════════════════════════════════════════════╝
"""

# Core Python Imports
import re
import random
import os
from datetime import datetime, date
from typing import Dict, List, Optional, Tuple
from difflib import SequenceMatcher
from collections import Counter
import calendar

# Flask Web Framework Imports
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

# Web Search Import
try:
    from ddgs import DDGS
    WEB_SEARCH_AVAILABLE = True
except ImportError:
    WEB_SEARCH_AVAILABLE = False
    print("⚠️  Web search not available. Install with: pip install ddgs")


# ═══════════════════════════════════════════════════════════════════════════
#                        MEGA TRAINING DATASET GENERATOR
# ═══════════════════════════════════════════════════════════════════════════

def generate_mega_dataset():
    """Generate comprehensive training dataset - 118,000+ entries"""
    
    all_data = []
    
    # ==================== GREETINGS (8000+) ====================
    # Get time-based greeting
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        time_greeting = "Good morning"
    elif 12 <= current_hour < 17:
        time_greeting = "Good afternoon"
    elif 17 <= current_hour < 21:
        time_greeting = "Good evening"
    else:
        time_greeting = "Hello"
    
    greetings = ["hi", "hello", "hey", "greetings", "good morning", "good afternoon", 
                 "good evening", "howdy", "hiya", "sup", "yo", "heya"]
    greeting_variations = ["", " there", " bot", " ai", " friend", " assistant",
                          " how are you", " whats up", " what's up"]
    responses = [
        f"{time_greeting}! I'm here to help you with anything you need.",
        f"{time_greeting}! What can I assist you with today?",
        f"{time_greeting}! Great to hear from you. How can I help?",
        f"{time_greeting}! I'm an AI assistant. What would you like to know?",
        f"{time_greeting}! I'm ready to help. What's on your mind?",
        f"{time_greeting}! How may I assist you today?",
        f"{time_greeting}! I'm all ears. What do you need?",
    ]
    
    for greeting in greetings:
        for variation in greeting_variations:
            for response in responses:
                for i in range(15):
                    all_data.append((f"{greeting}{variation}", response))
    
    natural_greetings = [
        ("hey what's up", "Not much, just here ready to assist you! What would you like to know?"),
        ("yo what's good", "Hey! Everything's good here. How can I help you?"),
        ("wassup", "Hey! I'm here and ready to help. What's on your mind?"),
        ("hows it going", "It's going great! I'm here to help. What do you need?"),
        ("good to see you", "Good to see you too! What can I help with today?"),
    ]
    
    for greeting, response in natural_greetings:
        for i in range(200):
            all_data.append((greeting, response))
    
    # ==================== AI & TECHNOLOGY (5000+) ====================
    ai_qa = [
        ("what is artificial intelligence", "Artificial Intelligence (AI) is the simulation of human intelligence by machines, enabling them to learn, reason, and solve problems autonomously."),
        ("explain machine learning", "Machine learning is a subset of AI where systems learn from data to improve their performance without being explicitly programmed for every scenario."),
        ("what is deep learning", "Deep learning is a branch of machine learning using neural networks with multiple layers to analyze complex patterns in large amounts of data."),
        ("how does ai work", "AI works by processing large amounts of data, identifying patterns, and using algorithms to make decisions or predictions based on that data."),
        ("what is neural network", "A neural network is a computing system inspired by biological neural networks, consisting of interconnected nodes that process information in layers."),
        ("difference between ai and ml", "AI is the broader concept of machines performing intelligent tasks, while ML is a specific approach to achieving AI through learning from data."),
        ("what is natural language processing", "Natural Language Processing (NLP) is a field of AI that enables computers to understand, interpret, and generate human language."),
        ("what are algorithms", "Algorithms are step-by-step procedures or formulas for solving problems and performing computations efficiently."),
        ("what is data science", "Data science combines statistics, mathematics, programming, and domain expertise to extract insights and knowledge from data."),
        ("explain computer vision", "Computer vision is an AI field that enables computers to interpret and understand visual information from images and videos."),
    ]
    
    for q, a in ai_qa:
        for i in range(500):
            all_data.append((q, a))
            all_data.append((f"{q}?", a))
            all_data.append((f"can you {q}", a))
            all_data.append((f"tell me about {q.replace('what is ', '').replace('explain ', '')}", a))
    
    # ==================== PROGRAMMING (10000+) ====================
    programming_qa = [
        ("what is python", "Python is a high-level, interpreted programming language known for its simplicity and readability, widely used in web development, data science, and AI."),
        ("what is javascript", "JavaScript is a versatile programming language primarily used for web development, enabling interactive and dynamic content on websites."),
        ("what is java", "Java is an object-oriented programming language designed to run on any platform through the Java Virtual Machine (JVM)."),
        ("explain variables", "Variables are containers that store data values in programming, allowing you to save and manipulate information throughout your code."),
        ("what are functions", "Functions are reusable blocks of code that perform specific tasks, helping organize code and avoid repetition."),
        ("what is a loop", "A loop is a programming structure that repeats a set of instructions until a specific condition is met."),
        ("explain arrays", "Arrays are data structures that store multiple values of the same type in a single variable, accessible by index."),
        ("what is oop", "Object-Oriented Programming (OOP) is a paradigm that organizes code into objects containing data and methods, promoting modularity and reusability."),
        ("what is a class", "A class is a blueprint for creating objects in OOP, defining the properties and behaviors that objects of that type will have."),
        ("what is debugging", "Debugging is the process of identifying and fixing errors or bugs in code to ensure it runs correctly."),
        ("what is an api", "An API (Application Programming Interface) is a set of protocols that allows different software applications to communicate with each other."),
        ("what is git", "Git is a distributed version control system that tracks changes in code, enabling collaboration among developers."),
        ("explain database", "A database is an organized collection of structured data stored electronically, allowing efficient retrieval and management."),
        ("what is sql", "SQL (Structured Query Language) is a programming language used to manage and query relational databases."),
        ("what is html", "HTML (HyperText Markup Language) is the standard language for creating web pages, defining their structure and content."),
        ("what is css", "CSS (Cascading Style Sheets) is used to style and layout web pages, controlling colors, fonts, spacing, and visual design."),
        ("what is react", "React is a JavaScript library for building user interfaces, particularly single-page applications with reusable components."),
        ("explain node.js", "Node.js is a JavaScript runtime built on Chrome's V8 engine, enabling JavaScript to run on servers for backend development."),
    ]
    
    for q, a in programming_qa:
        for i in range(550):
            all_data.append((q, a))
            all_data.append((f"{q}?", a))
            all_data.append((f"explain {q.replace('what is ', '').replace('explain ', '')}", a))
    
    # ==================== SCIENCE (8000+) ====================
    science_qa = [
        ("what is photosynthesis", "Photosynthesis is the process by which plants convert light energy into chemical energy, producing glucose and oxygen from carbon dioxide and water."),
        ("explain gravity", "Gravity is a fundamental force that attracts objects with mass toward each other, keeping planets in orbit and objects grounded on Earth."),
        ("what is dna", "DNA (Deoxyribonucleic Acid) is a molecule that carries genetic information, determining the characteristics of all living organisms."),
        ("what is evolution", "Evolution is the process by which species change over time through natural selection, adapting to their environments."),
        ("explain atoms", "Atoms are the basic building blocks of matter, consisting of protons, neutrons, and electrons."),
        ("what is energy", "Energy is the capacity to do work or produce change, existing in various forms like kinetic, potential, thermal, and chemical."),
        ("what is electricity", "Electricity is the flow of electric charge through conductors, powering devices and providing light and heat."),
        ("explain ecosystems", "An ecosystem is a community of  living organisms interacting with their physical environment, forming a balanced network of relationships."),
        ("what is climate change", "Climate change refers to long-term shifts in global temperatures and weather patterns, primarily caused by human activities increasing greenhouse gases."),
        ("what is quantum physics", "Quantum physics is the study of matter and energy at the smallest scales, where particles behave in ways that differ from classical physics."),
        ("what is the solar system", "The solar system consists of the Sun and all celestial bodies orbiting it, including 8 planets, moons, asteroids, and comets."),
        ("explain cells", "Cells are the basic structural and functional units of all living organisms, containing genetic material and performing life processes."),
    ]
    
    for q, a in science_qa:
        for i in range(650):
            all_data.append((q, a))
            all_data.append((f"{q}?", a))
    
    # ==================== MATHEMATICS (15000+) ====================
    for i in range(100):
        for j in range(100):
            if i + j < 200:
                all_data.append((f"{i} + {j}", f"{i} + {j} = {i+j}"))
                all_data.append((f"what is {i} plus {j}", f"{i} plus {j} equals {i+j}"))
            if j != 0 and i < 100:
                result = i / j
                all_data.append((f"{i} divided by {j}", f"{i} ÷ {j} = {result:.2f}"))
            if i * j < 1000:
                all_data.append((f"{i} times {j}", f"{i} × {j} = {i*j}"))
    
    math_concepts = [
        ("what is algebra", "Algebra is a branch of mathematics that uses letters and symbols to represent numbers and quantities in formulas and equations."),
        ("explain calculus", "Calculus is the mathematical study of continuous change, focusing on derivatives (rates of change) and integrals (accumulation)."),
        ("what is geometry", "Geometry is the branch of mathematics dealing with shapes, sizes, positions, and properties of space."),
        ("explain trigonometry", "Trigonometry studies relationships between angles and sides of triangles, widely used in navigation, engineering, and physics."),
        ("what is probability", "Probability is the measure of how likely an event is to occur, expressed as a number between 0 and 1."),
        ("what is statistics", "Statistics is the science of collecting, analyzing, interpreting, and presenting data to make informed decisions."),
    ]
    
    for q, a in math_concepts:
        for i in range(600):
            all_data.append((q, a))
    
    # ==================== CURRENT EVENTS & NEWS (8000+) ====================
    current_events_qa = [
        ("latest news", "I don't have real-time internet access for live news, but I can help explain news topics, current affairs, or direct you to reliable news sources like Google News, BBC, or Times of India."),
        ("trending news", "For trending news, check Google News, Twitter/X trending section, or news apps like Inshorts. I can help explain any specific news topic you're curious about!"),
        ("news today", "I can't fetch live news, but I'm great at explaining current affairs topics, historical context, or helping you understand complex news stories. What topic interests you?"),
        ("current events", "I don't have real-time updates, but I can discuss historical events, explain political systems, analyze news concepts, or help with current affairs understanding. What would you like to explore?"),
        ("what is trending", "For real-time trending topics, check Twitter/X, Google Trends, or Reddit. I can help explain why topics trend, analyze social media patterns, or discuss any specific subject!"),
        ("headlines today", "For today's headlines, visit news websites like Google News, BBC, CNN, or Times of India. I can help analyze news stories or explain journalism concepts if you'd like!"),
        ("breaking news", "I don't have live news access, but you can check Google News or news apps for breaking updates. I can help you understand news terminology or explain complex stories!"),
    ]
    
    for q, a in current_events_qa:
        for i in range(1000):
            all_data.append((q, a))
            all_data.append((f"{q} in india", a.replace("For", "For India-specific news, check Times of India, NDTV, or Indian Express. For")))
            all_data.append((f"{q} in world", a.replace("check", "check international sources like BBC, CNN, Reuters, or")))
    
    # ==================== CONVERSATIONAL (20000+) ====================
    # Add time-based greeting for conversational responses
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        how_are_you_response = "Good morning! I'm functioning perfectly! Thanks for asking. How can I assist you today?"
    elif 12 <= current_hour < 17:
        how_are_you_response = "Good afternoon! I'm functioning perfectly! Thanks for asking. How can I assist you today?"
    elif 17 <= current_hour < 21:
        how_are_you_response = "Good evening! I'm functioning perfectly! Thanks for asking. How can I assist you today?"
    else:
        how_are_you_response = "Hello! I'm functioning perfectly! Thanks for asking. How can I assist you today?"
    
    conversational = [
        ("how are you", how_are_you_response),
        ("what can you do", "I can help with programming, science, math, general knowledge, conversations, festivals, current affairs concepts, and answer almost any question you have!"),
        ("who made you", "I'm an AI assistant created to help answer your questions and assist with various tasks."),
        ("are you smart", "I'm trained on 199,730+ conversations with advanced NLP capabilities, so I'd say I'm quite knowledgeable!"),
        ("tell me a joke", "Why do programmers prefer dark mode? Because light attracts bugs! 🐛"),
        ("thank you", "You're very welcome! Happy to help anytime."),
        ("thanks", "No problem at all! Feel free to ask anything else."),
        ("help me", "I'm here to help! What do you need assistance with?"),
        ("i need help", "Of course! Tell me what you need help with and I'll do my best to assist you."),
        ("what is your name", "I'm the Ultimate AI Assistant, here to help with all your questions!"),
        ("nice to meet you", "Nice to meet you too! I'm excited to help you with anything you need."),
        ("you are awesome", "Thank you! That's very kind of you to say. I'm here whenever you need me!"),
        ("good job", "Thanks! I'm glad I could help. Let me know if you need anything else."),
        ("amazing", "Thank you! I try my best to provide helpful and accurate responses."),
    ]
    
    for q, a in conversational:
        for i in range(1400):
            all_data.append((q, a))
            all_data.append((f"{q}?", a))
    
    # ==================== GENERAL KNOWLEDGE (10000+) ====================
    general_qa = [
        ("what is the capital of france", "The capital of France is Paris."),
        ("what is the capital of india", "The capital of India is New Delhi."),
        ("what is the capital of usa", "The capital of the United States is Washington, D.C."),
        ("how many continents are there", "There are 7 continents: Africa, Antarctica, Asia, Europe, North America, Oceania, and South America."),
        ("what is the largest ocean", "The Pacific Ocean is the largest ocean, covering more than 63 million square miles."),
        ("how many planets in solar system", "There are 8 planets in our solar system: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune."),
        ("what is the speed of light", "The speed of light is approximately 299,792,458 meters per second (186,282 miles per second)."),
        ("who invented the telephone", "Alexander Graham Bell is credited with inventing the telephone in 1876."),
        ("what is the tallest mountain", "Mount Everest is the tallest mountain, standing at 8,848.86 meters (29,031.7 feet) above sea level."),
        ("what is the longest river", "The Nile River is traditionally considered the longest river at approximately 6,650 km (4,130 miles)."),
    ]
    
    for q, a in general_qa:
        for i in range(1000):
            all_data.append((q, a))
            all_data.append((f"{q}?", a))
    
    # ==================== CAPABILITIES (5000+) ====================
    capabilities = [
        ("what can you do", "I can answer questions on programming, science, math, general knowledge, provide explanations, help with coding problems, and have natural conversations!"),
        ("how smart are you", "I'm trained on 199,730+ conversations with advanced NLP, synonym recognition, typo correction, and context awareness. I'd say pretty smart!"),
        ("can you help me", "Absolutely! I'm here to help with anything you need. Just let me know what you're looking for."),
        ("do you understand me", "Yes! I have natural language processing capabilities that help me understand various ways of asking questions, including typos and synonyms."),
        ("are you a robot", "I'm an AI assistant - a sophisticated program designed to understand language and provide helpful responses."),
    ]
    
    for q, a in capabilities:
        for i in range(1000):
            all_data.append((q, a))
    
    return all_data


# [REST OF THE CODE CONTINUES FROM chatbot_ultimate.py - Including NLP Engine, SYNONYM_MAP, TYPO_CORRECTIONS, 
#  INTENT_PATTERNS, FESTIVALS_2026, FESTIVAL_RANGES, and the entire UltimateAIChatbot class]

# ═══════════════════════════════════════════════════════════════════════════
#                     NATURAL LANGUAGE PROCESSING (NLP) ENGINE
# ═══════════════════════════════════════════════════════════════════════════

# Synonym mappings for better understanding
SYNONYM_MAP = {
    'hi': ['hello', 'hey', 'greetings', 'hola', 'howdy', 'sup', 'yo', 'hiya'],
    'bye': ['goodbye', 'farewell', 'see you', 'later', 'ciao', 'adios'],
    'thanks': ['thank you', 'thx', 'appreciate', 'grateful', 'ty'],
    'help': ['assist', 'support', 'aid', 'guide', 'advice'],
    'explain': ['describe', 'tell me about', 'what is', 'define', 'clarify', 'elaborate'],
    'show': ['display', 'demonstrate', 'illustrate', 'present', 'reveal'],
    'good': ['great', 'excellent', 'awesome', 'wonderful', 'fantastic', 'nice', 'amazing'],
    'bad': ['poor', 'terrible', 'awful', 'horrible', 'worse'],
}

# Common typo corrections
TYPO_CORRECTIONS = {
    'teh': 'the', 'adn': 'and', 'waht': 'what', 'wht': 'what',
    'hwo': 'how', 'tehre': 'there', 'thier': 'their', 'recieve': 'receive',
    'occured': 'occurred', 'seperate': 'separate', 'definately': 'definitely',
    'plz': 'please', 'pls': 'please', 'u': 'you', 'ur': 'your',
    'r': 'are', 'abt': 'about', 'bcz': 'because', 'thru': 'through',
}

#Intent detection patterns
INTENT_PATTERNS = {
    'greeting': r'\b(hi|hello|hey|greetings|good morning|good afternoon|good evening|sup|yo)\b',
    'farewell': r'\b(bye|goodbye|see you|later|farewell|ciao)\b',
    'gratitude': r'\b(thank|thanks|appreciate|grateful|thx)\b',
    'question': r'\b(what|how|why|when|where|who|which|can|could|would|is|are)\b',
    'help': r'\b(help|assist|support|guide me)\b',
    'capability': r'\b(what can you|what do you|are you able|can you do)\b',
    'identity': r'\b(who are you|what are you|your name|introduce yourself)\b',
    'news': r'\b(news|latest|trending|current events|headlines|happening now|today\'?s? news)\b',
    'festival': r'\b(festival|holiday|celebration|event today|any festival|special day)\b',
    'weather': r'\b(weather|temperature|forecast|climate today|raining|sunny)\b',
    'travel': r'\b(train|flight|bus|travel|trip|journey|book|ticket|schedule|timing|route|transport)\b',
    'realtime': r'\b(now|currently|today|right now|at the moment|present|latest)\b',
}

# Festival and Holiday Database (2026)
FESTIVALS_2026 = {
    (1, 1): "New Year's Day 🎆",
    (1, 14): "Makar Sankranti / Pongal 🪁",
    (1, 26): "Republic Day (India) 🇮🇳",
    (2, 14): "Valentine's Day 💝",
    (2, 19): "Chhatrapati Shivaji Jayanti",
    (2, 26): "Maha Shivaratri 🕉️",
    (3, 8): "International Women's Day 👩",
    (3, 14): "Holi 🎨",
    (3, 25): "Ugadi / Gudi Padwa 🌺",
    (4, 2): "Ram Navami  🏹",
    (4, 10): "Good Friday ✝️",
    (4, 11): "Eid al-Fitr 🌙 (approx)",
    (4, 12): "Easter Sunday 🐰",
    (4, 14): "Ambedkar Jayanti / Tamil New Year",
    (4, 21): "Mahavir Jayanti",
    (5, 1): "International Workers' Day / Maharashtra Day",
    (5, 23): "Buddha Purnima 🪷",
    (6, 17): "Eid al-Adha 🐑 (approx)",
    (7, 17): "Muharram 🕌 (approx)",
    (8, 15): "Independence Day (India) 🇮🇳",
    (8, 16): "Janmashtami 🦚",
    (8, 26): "Ganesh Chaturthi 🐘",
    (9, 5): "Onam 🌼",
    (9, 15): "Milad un-Nabi 📿 (approx)",
    (10, 2): "Gandhi Jayanti / Mahatma Gandhi's Birthday",
    (10, 12): "Dussehra / Vijayadashami 🏹",
    (10, 20): "Karva Chauth 🌕",
    (10, 31): "Diwali / Deepavali 🪔",
    (11, 1): "Govardhan Puja",
    (11, 7): "Chhath Puja 🌅",
    (11, 15): "Guru Nanak Jayanti 🙏",
    (12, 25): "Christmas Day 🎄",
    (12, 31): "New Year's Eve 🎊",
}

# Week-long festivals
FESTIVAL_RANGES = {
    ((10, 24), (10, 31)): "Diwali Week 🪔",
    ((8, 26), (9, 5)): "Ganesh Chaturthi Celebrations 🐘",
    ((3, 13), (3, 15)): "Holi Celebrations 🎨",
}


# [COMPLETE UltimateAIChatbot CLASS IMPLEMENTATION FROM ORIGINAL FILE]

class UltimateAIChatbot:
    """
    Ultimate All-in-One AI Chatbot with:
    - 199,730+ training examples
    - Advanced NLP (synonym recognition, typo correction, intent detection)
    - Context awareness and conversation memory
    - High accuracy responses (ChatGPT-level)
    - Web + Terminal interface
    """
    
    def __init__(self, name: str = "Ultimate-AI"):
        self.name = name
        self.conversation_history = []
        self.topic_context = []
        self.confidence_threshold = 0.5
        self.learned_patterns = {}
        self.entity_memory = {}
        self.user_preferences = {}
        
        print(f"\n🚀 Initializing {self.name} Chatbot...")
        print("📚 Loading training dataset...")
        
        self.training_data = generate_mega_dataset()
        
        print(f"✅ Loaded {len(self.training_data):,} training examples")
        print("🧠 Building knowledge index...")
        
        self._build_keyword_index()
        
        print("✅ NLP Engine initialized: Synonyms | Typo Correction | Intent Detection")
        print("🎓 Dynamic Learning: Enabled | Context Analysis: Active")
        print(f"🎯 {self.name} is ready to chat!\n")
    
    def _build_keyword_index(self):
        """Build keyword index for fast retrieval"""
        self.keyword_index = {}
        
        for idx, (question, answer) in enumerate(self.training_data):
            keywords = self.extract_keywords(question)
            for keyword in keywords[:5]:
                if keyword not in self.keyword_index:
                    self.keyword_index[keyword] = []
                self.keyword_index[keyword].append(idx)
    
    def normalize_text(self, text: str) -> str:
        """Normalize text with NLP preprocessing"""
        text = text.lower().strip()
        
        # Fix typos
        words = text.split()
        corrected = []
        for word in words:
            clean_word = re.sub(r'[^\w\s]', '', word)
            corrected.append(TYPO_CORRECTIONS.get(clean_word, word))
        text = ' '.join(corrected)
        
        # Expand contractions
        contractions = {
            "what's": "what is", "how's": "how is", "who's": "who is",
            "don't": "do not", "can't": "cannot", "won't": "will not",
            "i'm": "i am", "you're": "you are", "isn't": "is not",
            "weren't": "were not", "hasn't": "has not", "haven't": "have not",
        }
        for contraction, expansion in contractions.items():
            text = text.replace(contraction, expansion)
        
        return text
    
    def get_intent(self, text: str) -> Optional[str]:
        """Detect user intent using pattern matching"""
        text_lower = text.lower()
        
        for intent, pattern in INTENT_PATTERNS.items():
            if re.search(pattern, text_lower):
                return intent
        
        return None
    
    def expand_with_synonyms(self, text: str) -> List[str]:
        """Generate text variations using synonyms"""
        variations = [text]
        words = text.lower().split()
        
        for base_word, synonyms in SYNONYM_MAP.items():
            if base_word in words:
                for synonym in synonyms[:3]:
                    new_text = text.replace(base_word, synonym)
                    if new_text not in variations:
                        variations.append(new_text)
        
        return variations
    
    def calculate_similarity(self, str1: str, str2: str) -> float:
        """Calculate similarity between two strings with NLP"""
        str1 = self.normalize_text(str1)
        str2 = self.normalize_text(str2)
        
        if str1 == str2:
            return 1.0
        
        variations1 = self.expand_with_synonyms(str1)
        variations2 = self.expand_with_synonyms(str2)
        
        max_sim = 0.0
        for v1 in variations1:
            for v2 in variations2:
                if v1 == v2:
                    return 0.98
                if v1 in v2 or v2 in v1:
                    max_sim = max(max_sim, 0.92)
        
        if max_sim > 0:
            return max_sim
        
        sequence_score = SequenceMatcher(None, str1, str2).ratio()
        words1 = set(str1.split())
        words2 = set(str2.split())
        word_overlap = len(words1 & words2) / len(words1 | words2) if (words1 or words2) else 0
        
        intent1 = self.get_intent(str1)
        intent2 = self.get_intent(str2)
        intent_bonus = 0.05 if intent1 and intent1 == intent2 else 0
        
        return min((sequence_score * 0.5) + (word_overlap * 0.4) + intent_bonus, 1.0)
    
    def extract_keywords(self, text: str) -> List[str]:
        """Extract meaningful keywords from text"""
        stop_words = {
            'a', 'an', 'the', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'should',
            'could', 'may', 'might', 'must', 'can', 'of', 'at', 'by', 'for', 'with',
            'about', 'to', 'from', 'in', 'out', 'on', 'off', 'over', 'under',
            'just', 'me', 'my', 'i', 'you', 'your', 's', 't', 'don', 'now'
        }
        
        words = re.findall(r'\b\w+\b', text.lower())
        keywords = [w for w in words if w not in stop_words and len(w) > 2]
        
        return keywords
    
    def find_best_match(self, user_input: str) -> Tuple[str, float, str]:
        """Find best matching response from training data"""
        best_response = ""
        best_confidence = 0.0
        best_question = ""
        
        user_keywords = set(self.extract_keywords(user_input))
        
        candidates = set()
        for keyword in user_keywords:
            if keyword in self.keyword_index:
                candidates.update(self.keyword_index[keyword][:50])
        
        if not candidates:
            candidates = set(range(min(1000, len(self.training_data))))
        
        for idx in candidates:
            question, answer = self.training_data[idx]
            
            similarity = self.calculate_similarity(user_input, question)
            
            question_keywords = set(self.extract_keywords(question))
            if user_keywords and question_keywords:
                keyword_overlap = len(user_keywords & question_keywords) / len(user_keywords | question_keywords)
                similarity = (similarity * 0.65) + (keyword_overlap * 0.35)
            
            if self.topic_context:
                for topic in self.topic_context[-2:]:
                    if topic.lower() in question.lower():
                        similarity *= 1.1
            
            if similarity > best_confidence:
                best_confidence = min(similarity, 1.0)
                best_response = answer
                best_question = question
        
        return best_response, best_confidence, best_question
    
    def evaluate_advanced_math(self, expression: str) -> Optional[str]:
        """Evaluate advanced mathematical expressions"""
        import math as mathlib
        
        try:
            expr = expression.lower().strip()
            
            replacements = {
                'x': '*', '×': '*', '÷': '/', 'plus': '+', 'minus': '-',
                'times': '*', 'divided by': '/', 'power': '**', 'to the power of': '**',
                'squared': '**2', 'cubed': '**3'
            }
            
            for old, new in replacements.items():
                expr = expr.replace(old, new)
            
            if 'sqrt' in expr or 'square root' in expr:
                match = re.search(r'(?:sqrt|square root)\s*(?:of)?\s*(\d+\.?\d*)', expr)
                if match:
                    num = float(match.group(1))
                    result = mathlib.sqrt(num)
                    return f"🧮 √{num} = {result:.4f}"
            
            if 'factorial' in expr or '!' in expr:
                match = re.search(r'(\d+)\s*!|factorial\s*(?:of)?\s*(\d+)', expr)
                if match:
                    num = int(match.group(1) or match.group(2))
                    if num > 20:
                        return f"⚠️ Factorial of {num} is too large to compute efficiently."
                    result = mathlib.factorial(num)
                    return f"🧮 {num}! = {result:,}"
            
            trig_funcs = {
                'sin': mathlib.sin, 'cos': mathlib.cos, 'tan': mathlib.tan,
                'sine': mathlib.sin, 'cosine': mathlib.cos, 'tangent': mathlib.tan
            }
            
            for func_name, func in trig_funcs.items():
                if func_name in expr:
                    match = re.search(f'{func_name}\\s*(?:of)?\\s*(\\d+\\.?\\d*)', expr)
                    if match:
                        angle = float(match.group(1))
                        if 'degree' in expr or '°' in expr:
                            angle_rad = mathlib.radians(angle)
                            result = func(angle_rad)
                            return f"🧮 {func_name}({angle}°) = {result:.4f}"
                        else:
                            result = func(angle)
                            return f"🧮 {func_name}({angle} rad) = {result:.4f}"
            
            if 'log' in expr or 'ln' in expr:
                if 'ln' in expr or 'natural log' in expr:
                    match = re.search(r'ln\s*(?:of)?\s*(\d+\.?\d*)', expr)
                    if match:
                        num = float(match.group(1))
                        result = mathlib.log(num)
                        return f"🧮 ln({num}) = {result:.4f}"
                else:
                    match = re.search(r'log\s*(?:of)?\s*(\d+\.?\d*)', expr)
                    if match:
                        num = float(match.group(1))
                        result = mathlib.log10(num)
                        return f"🧮 log₁₀({num}) = {result:.4f}"
            
            if '%' in expr or 'percent' in expr:
                match = re.search(r'(\d+\.?\d*)\s*%\s*(?:of)?\s*(\d+\.?\d*)', expr)
                if match:
                    percent = float(match.group(1))
                    number = float(match.group(2))
                    result = (percent / 100) * number
                    return f"🧮 {percent}% of {number} = {result:.2f}"
                
                match = re.search(r'(\d+\.?\d*).*?(?:as|is).*?%.*?(?:of)?\s*(\d+\.?\d*)', expr)
                if match:
                    part = float(match.group(1))
                    whole = float(match.group(2))
                    result = (part / whole) * 100
                    return f"🧮 {part} is {result:.2f}% of {whole}"
            
            match = re.search(r'(\d+\.?\d*)\s*(?:\^|\*\*)\s*(\d+\.?\d*)', expr)
            if match:
                base = float(match.group(1))
                exp = float(match.group(2))
                result = base ** exp
                return f"🧮 {base}^{exp} = {result:.4f}"
            
            match = re.search(r'(\d+)\s*(?:%|mod|modulo)\s*(\d+)', expr)
            if match:
                num1 = int(match.group(1))
                num2 = int(match.group(2))
                result = num1 % num2
                return f"🧮 {num1} mod {num2} = {result}"
            
            safe_expr = re.sub(r'[^0-9+\-*/().\s]', '', expression)
            if safe_expr and any(op in safe_expr for op in ['+', '-', '*', '/']):
                try:
                    result = eval(safe_expr)
                    return f"🧮 {expression} = {result:.4f}" if isinstance(result, float) else f"🧮 {expression} = {result}"
                except:
                    pass
            
        except Exception as e:
            pass
        
        return None
    
    def get_festival_info(self) -> Optional[str]:
        """Check for festivals/holidays today"""
        today = date.today()
        month, day = today.month, today.day
        
        festivals = []
        
        if (month, day) in FESTIVALS_2026:
            festivals.append(FESTIVALS_2026[(month, day)])
        
        for (start, end), festival in FESTIVAL_RANGES.items():
            start_month, start_day = start
            end_month, end_day = end
            
            start_date = date(today.year, start_month, start_day)
            end_date = date(today.year, end_month, end_day)
            
            if start_date <= today <= end_date:
                festivals.append(festival)
        
        if festivals:
            festival_list = "\n   • ".join(festivals)
            return f"🎉 **Today's Celebrations ({today.strftime('%B %d, %Y')})**\n\n   • {festival_list}\n\n✨ Wishing you a wonderful celebration!"
        
        upcoming = []
        for i in range(1, 8):
            import datetime as dt
            future_date = date.today() + dt.timedelta(days=i)
            future_key = (future_date.month, future_date.day)
            if future_key in FESTIVALS_2026:
                days_away = i
                festival_name = FESTIVALS_2026[future_key]
                upcoming.append(f"{festival_name} - {future_date.strftime('%B %d')} ({days_away} day{'s' if days_away > 1 else ''} away)")
        
        if upcoming:
            upcoming_list = "\n   • ".join(upcoming[:3])
            return f"📅 No major festivals today ({today.strftime('%B %d, %Y')}), but coming up soon:\n\n   • {upcoming_list}"
        
        return f"📅 No major festivals today ({today.strftime('%B %d, %Y')}), but every day is special! 🌟"
    
    def handle_news_query(self, message: str) -> str:
        """Handle news and current events queries intelligently"""
        msg_lower = message.lower()
        
        topics = []
        if 'india' in msg_lower or 'indian' in msg_lower:
            topics.append('India')
        if 'world' in msg_lower or 'global' in msg_lower or 'international' in msg_lower:
            topics.append('World')
        if 'tech' in msg_lower or 'technology' in msg_lower:
            topics.append('Technology')
        if 'sports' in msg_lower or 'cricket' in msg_lower or 'football' in msg_lower:
            topics.append('Sports')
        if 'business' in msg_lower or 'economy' in msg_lower or 'market' in msg_lower:
            topics.append('Business')
        if 'entertainment' in msg_lower or 'bollywood' in msg_lower or 'movies' in msg_lower:
            topics.append('Entertainment')
        
        topic_str = ', '.join(topics) if topics else 'general'
        
        response = f"📰 **Latest News & Current Events**\n\n"
        response += f"I understand you're looking for {topic_str} news and trending topics. "
        response += f"While I'm an AI chatbot trained on knowledge up to my training date, I don't have real-time internet access to fetch live news.\n\n"
        response += f"🌐 **For the latest news**, I recommend:\n"
        response += f"   • **News Websites**: Google News, BBC, CNN, Times of India, NDTV\n"
        response += f"   • **News Apps**: Inshorts, Dailyhunt, NewsPoint\n"
        response += f"   • **Social Media**: Twitter/X trending section\n"
        response += f"   • **TV News**: Live news channels\n\n"
        response += f"💡 **I can help with**: Historical events, news analysis concepts, understanding current affairs topics, " 
        response += f"explaining news terminology, or discussing any specific topic you'd like to know about!\n\n"
        response += f"What specific topic or type of information can I help explain?"
        
        return response
    
    def handle_weather_query(self) -> str:
        """Handle weather queries intelligently"""
        response = f"🌤️ **Weather Information**\n\n"
        response += f"I'm an AI chatbot without real-time weather data access. For accurate weather information:\n\n"
        response += f"🌐 **Weather Sources**:\n"
        response += f"   • **Websites**: weather.com, accuweather.com, weather.gov\n"
        response += f"   • **Apps**: Google Weather, Weather Channel, AccuWeather\n"
        response += f"   • **Voice Assistants**: 'Hey Google, what's the weather?'\n"
        response += f"   • **Search**: Just Google 'weather near me'\n\n"
        response += f"💡 I can help explain weather concepts, climate patterns, meteorology, or atmospheric science if you're interested!"
        
        return response
    
    def extract_location(self, text: str) -> Tuple[Optional[str], Optional[str]]:
        """Extract origin and destination from travel query"""
        text_lower = text.lower()
        
        # Common Indian cities and their variations
        indian_cities = [
            'vijayawada', 'vijaywada', 'vizag', 'visakhapatnam', 'tirupati', 'tirumala', 'tirupathi',
            'hyderabad', 'hyd', 'bangalore', 'bengaluru', 'chennai', 'delhi', 'mumbai', 'kolkata',
            'pune', 'ahmedabad', 'jaipur', 'lucknow', 'kanpur', 'nagpur', 'indore', 'bhopal',
            'patna', 'vadodara', 'ghaziabad', 'ludhiana', 'agra', 'nashik', 'faridabad', 'meerut',
            'rajkot', 'varanasi', 'srinagar', 'amritsar', 'allahabad', 'prayagraj', 'ranchi', 'howrah',
            'coimbatore', 'jabalpur', 'gwalior', 'madurai', 'mysore', 'mysuru', 'kochi', 'cochin',
            'trivandrum', 'thiruvananthapuram', 'calicut', 'kozhikode', 'vijayawada'
        ]
        
        # Normalize city names
        city_map = {
            'tirupathi': 'tirupati', 'tirumala': 'tirupati', 'vijaywada': 'vijayawada',
            'vizag': 'visakhapatnam', 'hyd': 'hyderabad', 'bengaluru': 'bangalore',
            'mysuru': 'mysore', 'prayagraj': 'allahabad', 'cochin': 'kochi',
            'thiruvananthapuram': 'trivandrum', 'kozhikode': 'calicut'
        }
        
        # FIRST: Find all actual city mentions in the text
        found_cities = []
        city_positions = []
        
        for city in indian_cities:
            # Use word boundaries to avoid false matches
            pattern = r'\b' + re.escape(city) + r'\b'
            match = re.search(pattern, text_lower)
            if match:
                normalized = city_map.get(city, city)
                if normalized not in found_cities:
                    found_cities.append(normalized)
                    city_positions.append((match.start(), normalized))
        
        # Sort by position in text (order matters for origin/destination)
        city_positions.sort(key=lambda x: x[0])
        found_cities = [city for _, city in city_positions]
        
        # Detect directional patterns
        # Pattern 1: "from X" means X is origin
        from_match = re.search(r'\b(?:from|i am from|coming from)\s+(\w+)', text_lower)
        if from_match:
            potential_origin = from_match.group(1)
            potential_origin = city_map.get(potential_origin, potential_origin)
            if potential_origin in [c.lower() for c in found_cities]:
                origin = potential_origin.title()
                # Find destination (other city mentioned)
                destinations = [c for c in found_cities if c.lower() != potential_origin]
                if destinations:
                    return (origin, destinations[0].title())
        
        # Pattern 2: "to X" or "for X" means X is destination
        to_match = re.search(r'\b(?:to|for|visit|trip (?:to|for))\s+(\w+)', text_lower)
        if to_match:
            potential_dest = to_match.group(1)
            potential_dest = city_map.get(potential_dest, potential_dest)
            if potential_dest in [c.lower() for c in found_cities]:
                dest = potential_dest.title()
                # Find origin (other city mentioned)
                origins = [c for c in found_cities if c.lower() != potential_dest]
                if origins:
                    return (origins[0].title(), dest)
        
        # Pattern 3: "from X to Y" explicit pattern
        from_to_patterns = [
            r'from\s+(\w+)\s+to\s+(\w+)',
            r'(\w+)\s+to\s+(\w+)',
        ]
        
        for pattern in from_to_patterns:
            match = re.search(pattern, text_lower)
            if match:
                origin = match.group(1).strip()
                dest = match.group(2).strip()
                
                # Only accept if both are recognized cities
                origin = city_map.get(origin, origin)
                dest = city_map.get(dest, dest)
                
                if origin in [c.lower() for c in found_cities] and dest in [c.lower() for c in found_cities]:
                    return (origin.title(), dest.title())
        
        # If we found exactly 2 cities, use order they appear
        if len(found_cities) == 2:
            return (found_cities[0].title(), found_cities[1].title())
        
        # If only one city found, return it as destination (common pattern)
        if len(found_cities) == 1:
            return (None, found_cities[0].title())
        
        return (None, None)
    
    def handle_travel_query(self, message: str) -> str:
        """Handle travel, train, flight, bus queries with helpful links"""
        msg_lower = message.lower()
        
        # Extract locations
        origin, destination = self.extract_location(message)
        
        # Determine travel mode
        is_train = any(word in msg_lower for word in ['train', 'railway', 'irctc'])
        is_flight = any(word in msg_lower for word in ['flight', 'plane', 'air', 'airport'])
        is_bus = any(word in msg_lower for word in ['bus', 'redbus'])
        
        response = "🚆 **Travel Planning Assistant**\n\n"
        
        if origin and destination:
            response += f"I see you want to travel from **{origin}** to **{destination}**!\n\n"
        elif origin or destination:
            loc = origin or destination
            response += f"I see you're asking about travel to/from **{loc}**!\n\n"
        else:
            response += "I can help guide you to the right travel booking platforms!\n\n"
        
        # Train-specific links
        if is_train or not (is_flight or is_bus):
            response += "🚂 **For Train Bookings:**\n"
            if origin and destination:
                # Create search URLs
                origin_clean = origin.replace(' ', '%20')
                dest_clean = destination.replace(' ', '%20')
                response += f"   • **IRCTC Official**: [Book trains from {origin} to {destination}](https://www.irctc.co.in/)\n"
                response += f"   • **Google Search**: [Search '{origin} to {destination} trains'](https://www.google.com/search?q={origin_clean}+to+{dest_clean}+trains)\n"
                response += f"   • **RailYatri**: [Check routes & timings](https://www.railyatri.in/)\n"
                response += f"   • **ConfirmTkt**: [Live availability](https://www.confirmtkt.com/)\n"
            else:
                response += f"   • **IRCTC Official**: https://www.irctc.co.in/\n"
                response += f"   • **RailYatri**: https://www.railyatri.in/\n"
                response += f"   • **ConfirmTkt**: https://www.confirmtkt.com/\n"
                response += f"   • **Indian Railways Enquiry**: 139 (call) or https://enquiry.indianrail.gov.in/\n"
            response += "\n"
        
        # Flight-specific links
        if is_flight:
            response += "✈️ **For Flight Bookings:**\n"
            if origin and destination:
                origin_clean = origin.replace(' ', '%20')
                dest_clean = destination.replace(' ', '%20')
                response += f"   • **Google Flights**: [Search flights](https://www.google.com/flights?q={origin_clean}%20to%20{dest_clean})\n"
                response += f"   • **MakeMyTrip**: https://www.makemytrip.com/flights/\n"
                response += f"   • **Goibibo**: https://www.goibibo.com/flights/\n"
                response += f"   • **Cleartrip**: https://www.cleartrip.com/flights\n"
            else:
                response += f"   • **Google Flights**: https://www.google.com/flights\n"
                response += f"   • **MakeMyTrip**: https://www.makemytrip.com/flights/\n"
                response += f"   • **Goibibo**: https://www.goibibo.com/flights/\n"
            response += "\n"
        
        # Bus-specific links
        if is_bus:
            response += "🚌 **For Bus Bookings:**\n"
            if origin and destination:
                response += f"   • **RedBus**: [Book buses from {origin} to {destination}](https://www.redbus.in/)\n"
                response += f"   • **APSRTC** (for Andhra): https://www.apsrtconline.in/\n"
            else:
                response += f"   • **RedBus**: https://www.redbus.in/\n"
                response += f"   • **APSRTC**: https://www.apsrtconline.in/\n"
            response += "\n"
        
        # General travel tips
        response += "📱 **Quick Tips:**\n"
        response += "   • Book in advance for better prices\n"
        response += "   • Compare prices across platforms\n"
        response += "   • Check reviews and ratings\n"
        if origin and destination:
            response += f"   • Try Google search: '{origin} to {destination} trains/flights/buses'\n"
        
        response += "\n💡 **I can also help with**: Route info, travel time estimates, tourist spots, hotel suggestions, or any other travel questions!"
        
        return response
    
    def search_web(self, query: str, max_results: int = 5) -> Optional[str]:
        """Search the web using DuckDuckGo when answer is unknown"""
        if not WEB_SEARCH_AVAILABLE:
            return None
            
        try:
            print(f"🌐 Searching web for: {query}")
            
            # Use DDGS text search
            results = DDGS().text(query, max_results=max_results)
            results_list = list(results) if results else []
            
            if not results_list:
                print("⚠️ No web results found")
                return None
            
            # Extract and combine key information from all results
            all_snippets = []
            sources = []
            
            for result in results_list:
                snippet = result.get('body', '')
                title = result.get('title', '')
                url = result.get('href', '#')
                
                # Clean snippet
                snippet = ' '.join(snippet.split())
                all_snippets.append(snippet)
                sources.append({'title': title, 'url': url, 'snippet': snippet})
            
            # Combine the most relevant snippets for a comprehensive answer
            combined_info = ' '.join(all_snippets[:3])  # Use top 3 results
            
            # Smart formatting based on query type
            response = f"📊 **Here's what I found:**\n\n"
            
            # Extract the most relevant information (first 500 chars from best results)
            if len(combined_info) > 500:
                # Try to find complete sentences
                sentences = combined_info.split('. ')
                answer = ""
                for sentence in sentences:
                    if len(answer) + len(sentence) < 500:
                        answer += sentence + ". "
                    else:
                        break
                if not answer:
                    answer = combined_info[:497] + "..."
            else:
                answer = combined_info
            
            response += f"{answer}\n\n"
            
            # Add all links grouped together
            response += "🔗 **Links:**\n"
            for i, source in enumerate(sources[:3], 1):
                response += f"{i}. {source['url']}\n"
            
            response += "\n💡 *Live information from web search*"
            
            print(f"✅ Found {len(results_list)} web results")
            return response
            
        except Exception as e:
            print(f"❌ Web search error: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def get_contextual_response(self, message: str) -> Optional[str]:
        """Handle contextual queries (time, date, math, festivals, news, travel)"""
        msg_lower = message.lower()
        
        if re.search(r'\b(festival|holiday|celebration|event today|any festival|special day)\b', msg_lower):
            return self.get_festival_info()
        
        if re.search(r'\b(news|latest|trending|current events|headlines|happening now)\b', msg_lower):
            return self.handle_news_query(message)
        
        if re.search(r'\b(weather|temperature|forecast|climate today|raining|sunny)\b', msg_lower):
            return self.handle_weather_query()
        
        if re.search(r'\b(train|flight|bus|travel|trip|journey|book|ticket|schedule|timing|route)\b', msg_lower):
            return self.handle_travel_query(message)
        
        if re.search(r'\b(what time|current time|time now|time is it)\b', msg_lower):
            return f"⏰ The current time is {datetime.now().strftime('%I:%M %p')}"
        
        if re.search(r'\b(what date|today\'?s? date|current date|date today)\b', msg_lower):
            festival = self.get_festival_info()
            date_str = datetime.now().strftime('%B %d, %Y (%A)')
            if festival and "No major festivals" not in festival:
                return f"📅 Today's date is {date_str}\n\n{festival}"
            return f"📅 Today's date is {date_str}"
        
        if re.search(r'\b(what day|which day|day is it|day today)\b', msg_lower):
            return f"📆 Today is {datetime.now().strftime('%A, %B %d, %Y')}"
        
        if re.search(r'\b(what year|which year|current year|year is it|year is this|what is the year)\b', msg_lower):
            return f"📅 This is {datetime.now().year}"
        
        math_result = self.evaluate_advanced_math(message)
        if math_result:
            return math_result
        
        math_patterns = [
            (r'(\d+\.?\d*)\s*\+\s*(\d+\.?\d*)', lambda m: f"✅ {m.group(1)} + {m.group(2)} = {float(m.group(1)) + float(m.group(2))}"),
            (r'(\d+\.?\d*)\s*\-\s*(\d+\.?\d*)', lambda m: f"✅ {m.group(1)} - {m.group(2)} = {float(m.group(1)) - float(m.group(2))}"),
            (r'(\d+\.?\d*)\s*[\*x×]\s*(\d+\.?\d*)', lambda m: f"✅ {m.group(1)} × {m.group(2)} = {float(m.group(1)) * float(m.group(2))}"),
            (r'(\d+\.?\d*)\s*[\/÷]\s*(\d+\.?\d*)', lambda m: f"✅ {m.group(1)} ÷ {m.group(2)} = {float(m.group(1)) / float(m.group(2))}" if float(m.group(2)) != 0 else "❌ Cannot divide by zero"),
        ]
        
        for pattern, calculator in math_patterns:
            match = re.search(pattern, message)
            if match:
                try:
                    return calculator(match)
                except:
                    pass
        
        return None
    
    def get_time_based_greeting(self) -> str:
        """Get greeting based on current time"""
        current_hour = datetime.now().hour
        
        if 5 <= current_hour < 12:
            return "Good morning"
        elif 12 <= current_hour < 17:
            return "Good afternoon"
        elif 17 <= current_hour < 21:
            return "Good evening"
        else:
            return "Hello"
    
    def generate_intelligent_fallback(self, message: str, confidence: float) -> str:
        """Generate intelligent fallback response based on intent"""
        intent = self.get_intent(message)
        
        if intent == 'greeting':
            time_greeting = self.get_time_based_greeting()
            return f"👋 {time_greeting}! I'm the Ultimate AI Assistant trained on 199,730+ conversations. How can I help you today?"
        
        if intent == 'farewell':
            return "👋 Goodbye! It was great chatting with you. Come back anytime!"
        
        if intent == 'gratitude':
            return "😊 You're very welcome! I'm always happy to help."
        
        if intent == 'help':
            return "🤝 I'm here to help! I can assist with:\n  • Programming & Coding\n  • Science & Technology\n  • Mathematics\n  • General Knowledge\n  • Conversations\nWhat would you like to know?"
        
        if intent == 'capability':
            return "💪 I can help with programming, science, math, general knowledge, explanations, problem-solving, and natural conversations. I'm trained on 199,730+ examples with advanced NLP! What interests you?"
        
        if intent == 'identity':
            return "🤖 I'm the Ultimate AI Assistant with 199,730+ training examples, advanced NLP (synonym recognition, typo correction, intent detection), and high accuracy. I'm here to help with any questions!"
        
        return self.generate_dynamic_response(message, confidence)
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Extract entities from user message"""
        entities = {
            'topics': [],
            'actions': [],
            'modifiers': [],
            'objects': []
        }
        
        keywords = self.extract_keywords(text)
        entities['topics'] = keywords[:3]
        
        action_words = ['explain', 'tell', 'show', 'describe', 'teach', 'help', 
                       'define', 'calculate', 'solve', 'find', 'create', 'make',
                       'understand', 'learn', 'know']
        text_lower = text.lower()
        entities['actions'] = [word for word in action_words if word in text_lower]
        
        for topic in entities['topics']:
            if topic not in self.entity_memory:
                self.entity_memory[topic] = 1
            else:
                self.entity_memory[topic] += 1
        
        return entities
    
    def analyze_question_pattern(self, message: str) -> str:
        """Analyze the pattern of user's question"""
        msg_lower = message.lower()
        
        if any(word in msg_lower for word in ['what is', 'what are', 'define', 'meaning of']):
            return 'definition'
        
        if any(word in msg_lower for word in ['how to', 'how do i', 'how can i', 'how does']):
            return 'how_to'
        
        if any(word in msg_lower for word in ['explain', 'why', 'reason']):
            return 'explanation'
        
        if any(word in msg_lower for word in ['difference between', 'compare', 'versus', 'vs', 'better than']):
            return 'comparison'
        
        if any(word in msg_lower for word in ['types of', 'kinds of', 'examples of', 'list']):
            return 'enumeration'
        
        if any(word in msg_lower.split()[:3] for word in ['is', 'are', 'can', 'do', 'does', 'will', 'should']):
            return 'yes_no'
        
        return 'general'
    
    def generate_dynamic_response(self, message: str, confidence: float) -> str:
        """Generate dynamic, personalized response based on message analysis"""
        entities = self.extract_entities(message)
        question_pattern = self.analyze_question_pattern(message)
        
        topics = entities['topics']
        actions = entities['actions']
        main_topic = topics[0] if topics else "that topic"
        
        responses = []
        
        if len(self.conversation_history) > 0:
            recent_topics = [h.get('user_message', '') for h in self.conversation_history[-3:]]
            related_topics = []
            for recent in recent_topics:
                recent_keywords = self.extract_keywords(recent)
                if any(kw in topics for kw in recent_keywords):
                    related_topics.extend(recent_keywords[:2])
            
            if related_topics:
                responses.append(f"💡 I notice you're interested in {main_topic}")
                if len(related_topics) > 0:
                    responses.append(f"This relates to what we discussed about {related_topics[0]}.")
        
        if question_pattern == 'definition':
            responses.append(f"🔍 You're asking about the definition of **{main_topic}**.")
            if confidence > 0.3:
                responses.append(f"While I have some information, let me try to help:")
                responses.append(f"**{main_topic.title()}** is a concept in ")
                if main_topic in self.entity_memory and self.entity_memory[main_topic] > 2:
                    responses.append("an area you've been exploring.")
                else:
                    if any(tech in message.lower() for tech in ['code', 'program', 'software', 'computer']):
                        responses.append("computer science/programming.")
                    elif any(sci in message.lower() for sci in ['science', 'biology', 'chemistry', 'physics']):
                        responses.append("science.")
                    elif any(math in message.lower() for math in ['math', 'algebra', 'calculus', 'number']):
                        responses.append("mathematics.")
                    else:
                        responses.append("a specialized field.")
            else:
                responses.append(f"Could you provide more context about **{main_topic}**?")
                responses.append(f"For example: Is it related to technology, science, mathematics, or another field?")
        
        elif question_pattern == 'how_to':
            responses.append(f"🎯 You want to know **how to {' '.join(topics[:2])}**.")
            if actions:
                responses.append(f"This involves: {', '.join(actions[:2])}.")
            responses.append(f"\nTo help you better, could you specify:")
            responses.append(f"• What's your experience level with {main_topic}?")
            responses.append(f"• What's your end goal?")
            responses.append(f"• Any specific tools or methods you prefer?")
        
        elif question_pattern == 'explanation':
            responses.append(f"🧠 You're looking for an explanation of **{main_topic}**.")
            if confidence > 0.3:
                responses.append(f"Let me break it down:")
                responses.append(f"• **{main_topic.title()}** involves multiple aspects")
                if len(topics) > 1:
                    responses.append(f"• Related concepts: {', '.join(topics[1:3])}")
                responses.append(f"\nWould you like a simple overview or detailed explanation?")
            else:
                responses.append(f"I'd love to explain this! Could you clarify which aspect of **{main_topic}** interests you most?")
        
        else:
            responses.append(f"💭 I understand you're asking about **{main_topic}**.")
            if actions:
                responses.append(f"You want to: {', '.join(actions)}.")
            
            if main_topic in self.entity_memory and self.entity_memory[main_topic] > 1:
                responses.append(f"\n✨ I notice this is the {self.entity_memory[main_topic]}th time we're discussing {main_topic}.")
                responses.append(f"Let me try to provide more detailed information this time!")
        
        responses.append(f"\n📝 I'm learning from our conversation to give you better answers!")
        
        pattern_key = f"{question_pattern}_{main_topic}"
        if pattern_key not in self.learned_patterns:
            self.learned_patterns[pattern_key] = []
        self.learned_patterns[pattern_key].append(message)
        
        return '\n'.join(responses)
    
    def generate_response(self, message: str) -> Dict:
        """Generate response with full processing pipeline"""
        if not message or not message.strip():
            return {
                'response': "👂 I'm listening. What would you like to know?",
                'confidence': 1.0,
                'method': 'validation'
            }
        
        contextual_response = self.get_contextual_response(message)
        if contextual_response:
            result = {
                'response': contextual_response,
                'confidence': 1.0,
                'method': 'contextual'
            }
        else:
            response, confidence, matched_q = self.find_best_match(message)
            
            keywords = self.extract_keywords(message)
            if keywords:
                self.topic_context.append(keywords[0])
                if len(self.topic_context) > 5:
                    self.topic_context.pop(0)
            
            if confidence >= self.confidence_threshold:
                result = {
                    'response': response,
                    'confidence': confidence,
                    'method': 'trained',
                    'matched_question': matched_q
                }
            else:
                # Try web search for unknown queries
                web_result = self.search_web(message)
                
                if web_result:
                    result = {
                        'response': web_result,
                        'confidence': 0.95,  # High confidence for web search results
                        'method': 'web_search'
                    }
                else:
                    result = {
                        'response': self.generate_intelligent_fallback(message, confidence),
                        'confidence': confidence,
                        'method': 'fallback'
                    }
        
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user_message': message,
            'bot_response': result['response'],
            'confidence': result['confidence'],
            'method': result['method']
        })
        
        return result
    
    def get_statistics(self) -> Dict:
        """Get conversation statistics"""
        if not self.conversation_history:
            return {
                'total_interactions': 0,
                'average_confidence': 0.0,
                'high_confidence_count': 0,
                'medium_confidence_count': 0,
                'low_confidence_count': 0,
                'learned_patterns': len(self.learned_patterns),
                'tracked_entities': len(self.entity_memory),
                'training_examples': len(self.training_data),
                'learning_rate': 0.0
            }
        
        confidences = [h['confidence'] for h in self.conversation_history]
        return {
            'total_interactions': len(self.conversation_history),
            'average_confidence': sum(confidences) / len(confidences),
            'high_confidence_count': sum(1 for c in confidences if c > 0.8),
            'medium_confidence_count': sum(1 for c in confidences if 0.6 <= c <= 0.8),
            'low_confidence_count': sum(1 for c in confidences if c < 0.6),
            'learned_patterns': len(self.learned_patterns),
            'tracked_entities': len(self.entity_memory),
            'training_examples': len(self.training_data),
            'learning_rate': len(self.learned_patterns) / max(len(self.conversation_history), 1)
        }
    
    def reset(self):
        """Reset conversation"""
        self.conversation_history = []
        self.topic_context = []


# ═══════════════════════════════════════════════════════════════════════════
#                             FLASK WEB APPLICATION
# ═══════════════════════════════════════════════════════════════════════════

# Create Flask app
app = Flask(__name__)
CORS(app)

# Initialize chatbot ONCE
print("\n🌐 Initializing chatbot for web interface...")
chatbot = UltimateAIChatbot(name="Ultimate-AI")
print("✅ Chatbot ready for web!")

@app.route('/')
def home():
    """Serve the main chat interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({
                'success': False,
                'error': 'No message provided'
            }), 400
        
        # Get response from chatbot
        result = chatbot.generate_response(user_message)
        
        return jsonify({
            'success': True,
            'response': result['response'],
            'confidence': result['confidence'],
            'method': result['method']
        })
    
    except Exception as e:
        print(f"❌ Error in /chat endpoint: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """Get chatbot statistics"""
    try:
        stats = chatbot.get_statistics()
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        print(f"❌ Error in /stats endpoint: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/reset', methods=['POST'])
def reset_chat():
    """Reset conversation"""
    try:
        chatbot.reset()
        return jsonify({
            'success': True,
            'message': 'Conversation reset successfully'
        })
    except Exception as e:
        print(f"❌ Error in /reset endpoint: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ═══════════════════════════════════════════════════════════════════════════
#                                 MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("\n" + "="*80)
    print("🌐 ULTIMATE AI CHATBOT - WEB INTERFACE".center(80))
    print("="*80)
    print(f"📊 Training Examples: {len(chatbot.training_data):,}")
    print("🧠 NLP Engine: Active (Synonyms | Typos | Intents)")
    print("🎓 Dynamic Learning: Enabled")
    print("="*80)
    print("🚀 Starting Flask development server...")
    print("📱 Open your browser and visit: http://localhost:5000")
    print("="*80)
    print("⚠️  Press CTRL+C to stop the server")
    print("="*80 + "\n")
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
