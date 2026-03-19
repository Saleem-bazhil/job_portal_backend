from django.urls import path
from .views import ChatMessageView, ConversationHistoryView, ClearConversationView, UserProfileView

urlpatterns = [
    path('chat/', ChatMessageView.as_view(), name='chat_message'),
    path('conversation/<str:session_id>/', ConversationHistoryView.as_view(), name='conversation_history'),
    path('conversation/clear/', ClearConversationView.as_view(), name='clear_conversation'),
    path('profile/<str:session_id>/', UserProfileView.as_view(), name='user_profile'),
]