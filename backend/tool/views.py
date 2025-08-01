from rest_framework.views import APIView
from rest_framework.response import Response
from .generator import get_product_response

class UnifiedChatbotAPIView(APIView):
    def post(self, request):
        user_message = request.data.get("message", "")
        bot_reply = get_product_response(user_message)
        return Response({"reply": bot_reply})
