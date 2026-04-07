from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ChatSession, Message
from .utils import conversational_chain, save_message
from .serializers import MessageSerializer, ChatSessionSerializer

@api_view(['POST'])
def send_message(request):
    user_message = request.data.get('message')
    session_id = request.data.get('session_id')

    if not user_message:
        return Response({"error": "Message is required"}, status=400)

    # Create new session if no session_id provided
    if not session_id:
        # Use first few words of message as title
        title = user_message[:60] + "..." if len(user_message) > 60 else user_message
        session = ChatSession.objects.create(title=title)
        session_id = session.id
    else:
        try:
            session = ChatSession.objects.get(id=session_id)
        except ChatSession.DoesNotExist:
            return Response({"error": "Session not found"}, status=404)

    # Save user message
    save_message(session_id, "user", user_message)

    # Get AI response with better error handling
    try:
        response = conversational_chain.invoke(
            {"question": user_message},
            config={"configurable": {"session_id": str(session_id)}}
        )
        ai_reply = response.content.strip()
        
        if not ai_reply:
            ai_reply = "Sorry, I couldn't generate a response. Please try again."

    except Exception as e:
        print(f"AI Error for session {session_id}: {str(e)}")  # This will show in terminal
        ai_reply = "Sorry, something went wrong while processing your request."

    # Save AI response
    save_message(session_id, "assistant", ai_reply)

    return Response({
        "session_id": session_id,
        "reply": ai_reply
    })


@api_view(['GET'])
def get_chat_history(request, session_id):
    try:
        messages = Message.objects.filter(session_id=session_id)
        serializer = MessageSerializer(messages, many=True)
        return Response({"messages": serializer.data, "session_id": session_id})
    except Exception as e:
        print(f"Error fetching history: {str(e)}")
        return Response({"messages": [], "session_id": session_id})


@api_view(['GET'])
def get_sessions(request):
    """Get all chat sessions"""
    sessions = ChatSession.objects.all().order_by('-created_at')
    serializer = ChatSessionSerializer(sessions, many=True)
    return Response({"sessions": serializer.data})