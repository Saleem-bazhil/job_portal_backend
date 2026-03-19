from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
import uuid
import json
from datetime import datetime

from .models import *
from .serializer import ChatMessageSerializer, ChatResponseSerializer, UserProfileSerializer
from .nlp_processor import LightweightNLP
from .job_search import SmartJobSearch

nlp_processor = LightweightNLP()
job_search = SmartJobSearch()

# Store conversation context in memory (in production, use Redis)
conversation_contexts = {}


class ChatMessageView(APIView):
    """
    Handle chat messages and generate responses
    """
    
    def post(self, request):
        serializer = ChatMessageSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        user_message = serializer.validated_data['message']
        session_id = serializer.validated_data.get('session_id')
        
        # Generate session ID if not provided
        if not session_id:
            session_id = str(uuid.uuid4())
        
        # Initialize conversation context for session
        if session_id not in conversation_contexts:
            conversation_contexts[session_id] = {
                "user_profile": {
                    "skills": [],
                    "interests": [],
                    "preferred_locations": [],
                    "experience_level": None
                },
                "conversation_history": [],
                "last_search": None
            }
        
        context = conversation_contexts[session_id]
        
        # Process message with NLP
        intent, confidence = nlp_processor.classify_intent(user_message)
        entities = nlp_processor.extract_entities(user_message)
        
        # Update user profile
        self._update_user_profile(context["user_profile"], entities)
        
        # Generate response
        response_text = self._generate_response(intent, entities, context, user_message)
        
        # Store conversation in database
        conversation, created = Conversation.objects.get_or_create(session_id=session_id)
        Message.objects.create(
            conversation=conversation,
            content=user_message,
            is_bot=False,
            intent=intent,
            entities=entities
        )
        
        Message.objects.create(
            conversation=conversation,
            content=response_text,
            is_bot=True,
            intent=intent
        )
        
        # Prepare response data
        response_data = {
            "response": response_text,
            "intent": intent,
            "confidence": confidence,
            "entities": entities,
            "session_id": session_id
        }
        
        # Add jobs if it was a job search
        if intent == "job_search":
            jobs = job_search.smart_search(entities, context["user_profile"])
            response_data["jobs"] = jobs[:5]  # Return top 5 jobs
        
        response_serializer = ChatResponseSerializer(data=response_data)
        if response_serializer.is_valid():
            return Response(response_serializer.validated_data)
        else:
            return Response(response_serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def _update_user_profile(self, profile, entities):
        """Update user profile with new information"""
        if entities.get("skills"):
            for skill in entities["skills"]:
                if skill not in profile["skills"]:
                    profile["skills"].append(skill)
        
        if entities.get("role"):
            for role in entities["role"]:
                if role not in profile["interests"]:
                    profile["interests"].append(role)
        
        if entities.get("location"):
            for location in entities["location"]:
                if location not in profile["preferred_locations"]:
                    profile["preferred_locations"].append(location)
        
        if entities.get("experience_level"):
            profile["experience_level"] = entities["experience_level"][0]
    
    def _generate_response(self, intent, entities, context, user_message):
        """Generate intelligent contextual response"""
        
        if intent == "greeting":
            if len(context["conversation_history"]) > 2:
                return "Hello again! How can I continue assisting with your job search?"
            return nlp_processor.get_response("greeting", entities)
        
        elif intent == "job_search":
            # Perform intelligent search
            jobs = job_search.smart_search(entities, context["user_profile"])
            response = job_search.format_job_results(jobs, entities)
            
            # Add contextual follow-up
            if jobs:
                if len(jobs) > 3:
                    response += "\n\n💬 **Want to**:\n• Refine these results\n• Get application tips\n• See salary information\n• Explore career paths"
                else:
                    response += "\n\n💡 Need help broadening your search or considering related roles?"
            else:
                response += "\n\n🎯 **I can help you**:\n• Explore alternative career paths\n• Identify in-demand skills\n• Prepare for interviews\n• Improve your resume"
            
            return response
        
        elif intent in ["career_advice", "faq", "salary_info"]:
            base_response = nlp_processor.get_response(intent, entities)
            
            # Add personalized advice based on profile
            profile = context["user_profile"]
            if profile["skills"] and intent == "career_advice":
                base_response += f"\n\nBased on your skills in {', '.join(profile['skills'][:2])}, you might want to explore advanced certifications or specialized roles."
            
            return base_response
        
        elif intent == "thanks":
            return nlp_processor.get_response("thanks")
        
        elif intent == "help":
            return self._get_help_response(context)
        
        elif intent == "goodbye":
            return nlp_processor.get_response("goodbye")
        
        else:
            return self._handle_unknown_query(user_message)
    
    def _get_help_response(self, context):
        """Get contextual help response"""
        profile = context["user_profile"]
        
        response = "💡 **How I Can Help You**:\n\n"
        
        if profile["skills"]:
            response += f"Based on your profile, I can:\n"
            response += f"• Find jobs matching {', '.join(profile['skills'][:2])}\n"
            response += f"• Suggest career paths for your skills\n"
            response += f"• Provide interview preparation tips\n"
        else:
            response += "• Search jobs by role, skills, or location\n"
            response += "• Provide career advice and guidance\n"
            response += "• Help with applications and interviews\n"
        
        response += "\n🔍 **Try asking**:\n"
        response += "• 'Find remote Python jobs'\n"
        response += "• 'Career advice for developers'\n"
        response += "• 'What jobs fit my skills?'\n"
        response += "• 'Show me my profile'"
        
        return response
    
    def _handle_unknown_query(self, user_input):
        """Intelligently handle unknown queries"""
        input_lower = user_input.lower()
        
        # Check for potential job search queries
        job_indicators = ["job", "work", "career", "hire", "position", "role", "opportunity"]
        if any(indicator in input_lower for indicator in job_indicators):
            return "I'd be happy to help you search for jobs! Could you tell me what type of role you're looking for, or what skills you have?"
        
        # Check for skill-related queries
        skill_indicators = ["know", "skill", "experience", "learn", "study"]
        if any(indicator in input_lower for indicator in skill_indicators):
            return "Thanks for sharing! I've noted your skills. Would you like me to find jobs that match your expertise, or provide career development advice?"
        
        # Default response
        return "I'm here to assist with your job search and career development! You can ask me to find jobs, get career advice, or help with applications. What would you like to do today?"


class ConversationHistoryView(APIView):
    """
    Retrieve conversation history for a session
    """
    
    def get(self, request, session_id):
        try:
            conversation = Conversation.objects.get(session_id=session_id)
            messages = conversation.messages.all().order_by('timestamp')
            
            history = []
            for message in messages:
                history.append({
                    "content": message.content,
                    "is_bot": message.is_bot,
                    "timestamp": message.timestamp,
                    "intent": message.intent
                })
            
            return Response({"messages": history})
        except Conversation.DoesNotExist:
            return Response({"messages": []})


class ClearConversationView(APIView):
    """
    Clear conversation history for a session
    """
    
    def post(self, request):
        session_id = request.data.get('session_id')
        if session_id in conversation_contexts:
            del conversation_contexts[session_id]
        
        if session_id:
            Conversation.objects.filter(session_id=session_id).delete()
        
        return Response({"status": "conversation cleared"})


class UserProfileView(APIView):
    """
    Get user profile for a session
    """
    
    def get(self, request, session_id):
        try:
            profile = UserProfile.objects.get(session_id=session_id)
            serializer = UserProfileSerializer(profile)
            return Response(serializer.data)
        except UserProfile.DoesNotExist:
            return Response({
                "session_id": session_id,
                "skills": [],
                "interests": [],
                "preferred_locations": [],
                "experience_level": None
            })