from django.urls import path
from .views import UnifiedChatbotAPIView

urlpatterns = [
    path("chat/", UnifiedChatbotAPIView.as_view()),
]
