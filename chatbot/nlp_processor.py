import re
import json
import random
from collections import defaultdict

class LightweightNLP:
    def __init__(self):
        # Enhanced intents with semantic patterns
        self.intents = {
            "greeting": {
                "patterns": [
                    "hello", "hi", "hey", "good morning", "good afternoon", 
                    "good evening", "howdy", "what's up", "hi there", "hello there",
                    "greetings", "hey there", "how are you", "what's happening"
                ],
                "responses": [
                    "Hello! Welcome to JobPortal AI Assistant. How can I help you with your job search today?",
                    "Hi there! Ready to find your dream job? I'm here to help!",
                    "Welcome! I'm your AI job search assistant. What can I help you find?"
                ],
                "keywords": ["hello", "hi", "hey", "greeting", "morning", "afternoon", "evening"]
            },
            "job_search": {
                "patterns": [
                    "find jobs", "search jobs", "looking for job", "job openings",
                    "available positions", "hiring", "job search", "find work",
                    "job opportunities", "career opportunities", "i need a job",
                    "looking for work", "find employment", "job vacancy", "jobs",
                    "search for jobs", "find me a job", "job search help",
                    "I want to work as", "show me jobs for", "find positions for",
                    "looking for a position as", "search for roles", "hiring for",
                    "opportunities for", "roles available", "positions open"
                ],
                "responses": [
                    "I can help you find the perfect job! What role or position are you looking for?",
                    "Let me search our job database for you. What type of work interests you?",
                    "Great! Tell me about the job you're seeking - role, skills, or location preferences."
                ],
                "keywords": ["job", "work", "position", "role", "hire", "career", "opportunity", "opening", "vacancy"]
            },
            "goodbye": {
                "patterns": [
                    "bye", "goodbye", "see you", "quit", "exit", "stop",
                    "thanks bye", "thank you goodbye", "later", "cya",
                    "that's all", "I'm done", "end chat", "close"
                ],
                "responses": [
                    "Goodbye! Wishing you the best in your job search journey!",
                    "See you soon! Feel free to come back for more job search assistance.",
                    "Goodbye! Hope you find your perfect job opportunity!"
                ],
                "keywords": ["bye", "goodbye", "exit", "quit", "stop", "later"]
            },
            "help": {
                "patterns": [
                    "help", "what can you do", "how does this work", "support",
                    "assistance", "guide me", "options", "commands", "how to use",
                    "what help can you provide", "show me how to search", "what can you help with"
                ],
                "responses": [
                    "I'm your AI job search assistant! I can: 1) Search jobs by role/skills/location 2) Provide career advice 3) Help with applications 4) Answer job-related questions. What would you like to do?",
                    "I specialize in job search assistance! I can find opportunities, provide career guidance, and help with your job hunt. Just tell me what you need!"
                ],
                "keywords": ["help", "support", "assistance", "guide", "how to", "what can you"]
            },
            "faq": {
                "patterns": [
                    "how to apply", "application process", "requirements",
                    "qualifications", "experience needed", "what documents",
                    "resume tips", "cover letter", "application help",
                    "how do i apply", "application procedure", "hiring process",
                    "what do i need to apply", "application requirements", "resume help",
                    "cv tips", "interview process"
                ],
                "responses": [
                    "For most jobs, you'll need: A professional resume, tailored cover letter, relevant experience, and sometimes a portfolio. Each company has specific requirements I can help you with.",
                    "The typical application process: 1) Submit resume/cover letter 2) Initial screening 3) Interviews 4) Possible assessments 5) Job offer. I can provide specific guidance for different roles."
                ],
                "keywords": ["apply", "application", "resume", "cv", "cover letter", "interview", "hiring process"]
            },
            "thanks": {
                "patterns": [
                    "thanks", "thank you", "thank you very much", "appreciate it",
                    "thanks a lot", "thx", "ty", "thank you so much", "grateful",
                    "appreciate your help", "thanks for the help"
                ],
                "responses": [
                    "You're welcome! Happy to help with your career journey.",
                    "Glad I could assist! Let me know if you need anything else.",
                    "You're welcome! Wishing you success in your job search!"
                ],
                "keywords": ["thank", "thanks", "appreciate", "grateful"]
            },
            "career_advice": {
                "patterns": [
                    "career advice", "job tips", "how to get hired", "interview tips",
                    "resume help", "career guidance", "job hunt tips", "career path",
                    "how to improve resume", "interview preparation", "career growth",
                    "professional development", "job search tips", "career suggestions"
                ],
                "responses": [
                    "I can provide career advice! For better job prospects: 1) Tailor your resume for each application 2) Network professionally 3) Develop in-demand skills 4) Prepare thoroughly for interviews. What specific advice do you need?",
                    "Career success tips: Keep learning new skills, build a strong professional network, maintain an updated portfolio, and practice interview techniques. How can I help you specifically?"
                ],
                "keywords": ["advice", "tips", "career", "interview", "resume", "professional", "development"]
            },
            "salary_info": {
                "patterns": [
                    "salary", "pay", "compensation", "how much does it pay",
                    "salary range", "expected salary", "pay scale", "wages",
                    "how much can I earn", "salary information", "compensation package"
                ],
                "responses": [
                    "I can provide salary information for different roles! Salaries vary by location, experience, and company. Tell me the role you're interested in, and I'll give you current market rates.",
                    "Salary ranges depend on factors like location, experience level, and company size. I can help you understand typical compensation for specific roles."
                ],
                "keywords": ["salary", "pay", "compensation", "wage", "earn", "income"]
            }
        }
        
        # Semantic similarity word groups
        self.semantic_groups = {
            "job_related": {"job", "work", "career", "employment", "position", "role", "opportunity"},
            "search_related": {"find", "search", "look", "seek", "hunt", "discover"},
            "tech_skills": {"python", "java", "javascript", "programming", "coding", "developer", "engineer"},
            "location_related": {"location", "city", "remote", "onsite", "hybrid", "place"}
        }
    
    def preprocess_text(self, text):
        """Clean and preprocess text"""
        text = text.lower().strip()
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        text = re.sub(r'\s+', ' ', text)
        return text
    
    def calculate_semantic_similarity(self, text1, text2):
        """Calculate semantic similarity between two texts using word overlap and semantic groups"""
        words1 = set(text1.split())
        words2 = set(text2.split())
        
        # Direct word overlap
        direct_overlap = len(words1.intersection(words2))
        
        # Semantic group overlap
        semantic_overlap = 0
        for group_name, group_words in self.semantic_groups.items():
            if any(word in words1 for word in group_words) and any(word in words2 for word in group_words):
                semantic_overlap += 1
        
        # Calculate similarity score
        total_score = direct_overlap + (semantic_overlap * 0.5)
        max_possible = max(len(words1), len(words2)) + len(self.semantic_groups) * 0.5
        
        return total_score / max_possible if max_possible > 0 else 0
    
    def classify_intent(self, text):
        """Advanced intent classification using semantic similarity"""
        processed_text = self.preprocess_text(text)
        
        if not processed_text:
            return "unknown", 0.0
        
        best_intent = "unknown"
        best_score = 0.0
        
        for intent, data in self.intents.items():
            # Check direct patterns
            for pattern in data["patterns"]:
                if pattern in processed_text:
                    return intent, 1.0
            
            # Calculate semantic similarity with patterns
            max_pattern_score = 0
            for pattern in data["patterns"]:
                similarity = self.calculate_semantic_similarity(processed_text, pattern)
                max_pattern_score = max(max_pattern_score, similarity)
            
            # Check keyword matches
            keyword_score = 0
            for keyword in data["keywords"]:
                if keyword in processed_text:
                    keyword_score += 1
            
            keyword_score = min(keyword_score / 3, 1.0)  # Normalize
            
            # Combine scores
            total_score = (max_pattern_score * 0.7) + (keyword_score * 0.3)
            
            if total_score > best_score:
                best_score = total_score
                best_intent = intent
        
        # Threshold for confidence
        if best_score > 0.3:
            return best_intent, best_score
        else:
            return "unknown", best_score
    
    def extract_entities(self, text):
        """Advanced entity extraction with context awareness"""
        text_lower = text.lower()
        
        # Enhanced entity dictionaries
        entities = {
            "role": [],
            "role_category": [],
            "skills": [],
            "skill_categories": [],
            "location": [],
            "work_mode": [],
            "experience_level": []
        }
        
        # Role extraction with categories
        role_patterns = {
            "developer": [
                "developer", "programmer", "coder", "software engineer", "web developer",
                "mobile developer", "frontend developer", "backend developer", "full stack developer"
            ],
            "engineer": [
                "engineer", "devops engineer", "machine learning engineer", "data engineer",
                "systems engineer", "cloud engineer", "security engineer"
            ],
            "data_science": [
                "data scientist", "data analyst", "ml engineer", "ai engineer",
                "business analyst", "research scientist"
            ],
            "management": [
                "manager", "project manager", "product manager", "team lead",
                "director", "cto", "head of"
            ],
            "design": [
                "designer", "ux designer", "ui designer", "graphic designer",
                "product designer"
            ]
        }
        
        # Skill extraction
        skill_categories = {
            "programming": ["python", "java", "javascript", "typescript", "c++", "c#", "go", "rust"],
            "web": ["html", "css", "react", "angular", "vue", "node.js", "django", "flask"],
            "databases": ["sql", "mysql", "postgresql", "mongodb", "redis"],
            "cloud": ["aws", "azure", "gcp", "docker", "kubernetes", "terraform"],
            "data_science": ["machine learning", "deep learning", "tensorflow", "pytorch", "pandas"]
        }
        
        # Location and work mode
        locations = [
            "new york", "san francisco", "london", "chicago", "boston", "austin",
            "seattle", "los angeles", "remote", "hybrid", "onsite"
        ]
        
        experience_levels = {
            "entry": ["entry level", "junior", "fresh graduate", "0-1 years", "1-2 years"],
            "mid": ["mid level", "intermediate", "2-4 years", "3-5 years"],
            "senior": ["senior", "lead", "principal", "4-7 years", "5+ years"]
        }
        
        # Extract roles and categories
        for category, roles in role_patterns.items():
            for role in roles:
                if role in text_lower:
                    entities["role"].append(role)
                    if category not in entities["role_category"]:
                        entities["role_category"].append(category)
        
        # Extract skills and categories
        for category, skills in skill_categories.items():
            for skill in skills:
                if skill in text_lower:
                    entities["skills"].append(skill)
                    if category not in entities["skill_categories"]:
                        entities["skill_categories"].append(category)
        
        # Extract locations and work modes
        for location in locations:
            if location in text_lower:
                entities["location"].append(location)
                if location in ["remote", "hybrid", "onsite"]:
                    entities["work_mode"].append(location)
        
        # Extract experience levels
        for level, patterns in experience_levels.items():
            for pattern in patterns:
                if pattern in text_lower:
                    entities["experience_level"].append(level)
                    break
        
        return entities
    
    def get_response(self, intent, entities=None, context=None):
        """Get contextual response based on intent and entities"""
        if intent in self.intents:
            base_response = random.choice(self.intents[intent]["responses"])
            
            # Add contextual information
            if entities:
                if intent == "job_search" and entities.get("role"):
                    role_info = f" I see you're interested in {', '.join(entities['role'][:2])} roles."
                    base_response = base_response.replace(".", f".{role_info}")
                
                if entities.get("skills"):
                    skills_info = f" Your skills in {', '.join(entities['skills'][:3])} are valuable!"
                    if "." in base_response:
                        base_response = base_response.replace(".", f".{skills_info}")
                    else:
                        base_response += skills_info
            
            return base_response
        else:
            return "I'm here to help with your job search! You can ask me to find jobs, get career advice, or learn about application processes. How can I assist you today?"