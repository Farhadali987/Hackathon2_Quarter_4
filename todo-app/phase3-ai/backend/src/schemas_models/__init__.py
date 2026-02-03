"""
Schemas package for the Todo Application backend
Contains Pydantic models for API request/response validation
"""

# Import everything from the base schemas module
from .base_schemas import *
from .chat_schemas import *

# Define what gets exported when someone does "from schemas import *"
__all__ = [
    'ChatRequest',
    'ChatResponse',
    'TaskSchema',
    'MessageSchema',
    'ErrorResponse',
    'ChatMessageRequest',
    'ChatMessageResponse',
    'StartConversationRequest',
    'StartConversationResponse',
    'ChatMessageSchema',
    'GetConversationHistoryResponse',
    'MessageType',
    'MessageRole',
    # Add other exports as needed
]