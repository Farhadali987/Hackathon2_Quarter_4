"""
AI Assistant Agent for providing intelligent suggestions and recommendations
Implements the AI Assistant Agent specification from the project requirements
"""

import asyncio
import json
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from pydantic import BaseModel, Field
import openai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")


class SuggestionType(str, Enum):
    PRIORITY = "priority"
    CATEGORY = "category"
    TIME = "time"
    ALL = "all"


class Suggestion(BaseModel):
    """Model for individual suggestion"""
    type: SuggestionType
    value: str
    confidence: float
    rationale: str


class AISuggestionRequest(BaseModel):
    """Model for AI suggestion requests"""
    type: SuggestionType = SuggestionType.ALL
    todo_data: Optional[Dict[str, Any]] = None
    user_context: Optional[Dict[str, Any]] = None


class AISuggestionResponse(BaseModel):
    """Model for AI suggestion responses"""
    suggestions: List[Suggestion]
    user_id: Optional[str] = None


class AIAssistantAgent:
    """
    AI agent that provides intelligent suggestions and recommendations for todo management
    """
    
    def __init__(self):
        self.priority_weights = {
            "urgent": 4,
            "high": 3,
            "medium": 2,
            "low": 1
        }
        
        # Common categories based on typical todo patterns
        self.known_categories = [
            "work", "personal", "health", "shopping", "finance", "education", 
            "social", "travel", "home", "tech", "creative", "admin", "errands"
        ]
    
    def suggest_priority(self, title: str, description: str = "", due_date: Optional[str] = None) -> Suggestion:
        """
        Suggest a priority level for a todo based on its content
        """
        # Analyze the title and description for urgency cues
        title_lower = title.lower()
        description_lower = description.lower() if description else ""
        combined_text = f"{title_lower} {description_lower}"
        
        # Check for urgency indicators
        urgency_indicators = [
            "urgent", "asap", "immediately", "important", "critical", "crucial", 
            "emergency", "deadline", "due", "crisis", "must", "need to", "required"
        ]
        
        # Count urgency indicators
        urgency_count = sum(1 for indicator in urgency_indicators if indicator in combined_text)
        
        # Check due date proximity if provided
        time_factor = 0
        if due_date:
            try:
                due_datetime = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                time_diff = due_datetime - datetime.now()
                
                if time_diff.days <= 1:
                    time_factor = 2  # Very close deadline
                elif time_diff.days <= 3:
                    time_factor = 1  # Close deadline
            except:
                pass  # Invalid date format
        
        # Calculate priority based on factors
        if urgency_count >= 2 or (urgency_count >= 1 and time_factor >= 1):
            priority = "urgent"
            rationale = f"Multiple urgency indicators found in title/description or due date is very close"
        elif urgency_count == 1 or time_factor == 2:
            priority = "high"
            rationale = f"Found urgency indicators or due date is very close"
        elif time_factor == 1:
            priority = "high"
            rationale = f"Due date is close"
        else:
            priority = "medium"  # Default for normal tasks
            rationale = f"No specific urgency indicators found"
        
        confidence = min(0.7 + (urgency_count * 0.1) + (time_factor * 0.1), 0.95)
        
        return Suggestion(
            type=SuggestionType.PRIORITY,
            value=priority,
            confidence=confidence,
            rationale=rationale
        )
    
    def suggest_category(self, title: str, description: str = "") -> Suggestion:
        """
        Suggest a category for a todo based on its content
        """
        title_lower = title.lower()
        description_lower = description.lower() if description else ""
        combined_text = f"{title_lower} {description_lower}"
        
        # Match against known categories
        best_match = "other"
        best_match_score = 0
        
        for category in self.known_categories:
            # Count occurrences of category-related terms
            score = 0
            
            # Some categories have multiple related terms
            category_terms = {
                "work": ["work", "meeting", "project", "office", "colleague", "boss", "job", "career", "professional"],
                "health": ["health", "doctor", "medical", "appointment", "exercise", "diet", "wellness", "medicine", "therapy"],
                "shopping": ["buy", "purchase", "shop", "store", "market", "grocery", "order", "list"],
                "finance": ["money", "bill", "payment", "bank", "financial", "tax", "insurance", "budget"],
                "education": ["study", "learn", "course", "class", "school", "university", "assignment", "exam"],
                "social": ["meet", "friend", "family", "party", "event", "date", "dinner", "lunch"],
                "travel": ["trip", "travel", "flight", "hotel", "vacation", "visit", "destination", "booking"],
                "home": ["home", "house", "clean", "repair", "maintain", "garden", "chores"]
            }
            
            terms = category_terms.get(category, [category])
            for term in terms:
                score += combined_text.count(term)
            
            if score > best_match_score:
                best_match_score = score
                best_match = category
        
        confidence = min(0.5 + (best_match_score * 0.1), 0.95)
        if best_match_score == 0:
            confidence = 0.3  # Low confidence if no matches found
        
        rationale = f"Based on keywords in title/description" if best_match_score > 0 else f"No clear category indicators found"
        
        return Suggestion(
            type=SuggestionType.CATEGORY,
            value=best_match,
            confidence=confidence,
            rationale=rationale
        )
    
    def suggest_time(self, title: str, user_schedule: Optional[Dict[str, Any]] = None) -> Suggestion:
        """
        Suggest an optimal time for a todo based on its nature and user's schedule
        """
        # This would be more sophisticated in a real implementation
        # For now, we'll provide basic suggestions based on todo content
        
        title_lower = title.lower()
        
        # Identify task type to suggest appropriate time
        morning_tasks = ["exercise", "meditate", "plan", "review", "read", "breakfast"]
        afternoon_tasks = ["meeting", "call", "errand", "appointment", "lunch"]
        evening_tasks = ["dinner", "relax", "watch", "cook", "clean"]
        
        suggested_time = "anytime"
        rationale = "Task can be done anytime"
        
        for task in morning_tasks:
            if task in title_lower:
                suggested_time = "morning"
                rationale = f"Task '{task}' is typically done in the morning"
                break
        
        for task in afternoon_tasks:
            if task in title_lower and suggested_time == "anytime":
                suggested_time = "afternoon"
                rationale = f"Task '{task}' is typically done in the afternoon"
                break
        
        for task in evening_tasks:
            if task in title_lower and suggested_time == "anytime":
                suggested_time = "evening"
                rationale = f"Task '{task}' is typically done in the evening"
                break
        
        # If user schedule is provided, try to integrate with it
        if user_schedule:
            # This would involve more complex scheduling logic in a real implementation
            pass
        
        return Suggestion(
            type=SuggestionType.TIME,
            value=suggested_time,
            confidence=0.7,
            rationale=rationale
        )
    
    async def get_suggestions(self, request: AISuggestionRequest) -> AISuggestionResponse:
        """
        Get AI-powered suggestions based on the request
        """
        suggestions = []
        
        # Prepare todo data
        title = (request.todo_data or {}).get("title", "")
        description = (request.todo_data or {}).get("description", "")
        due_date = (request.todo_data or {}).get("due_date")
        
        if request.type in [SuggestionType.PRIORITY, SuggestionType.ALL]:
            priority_suggestion = self.suggest_priority(title, description, due_date)
            suggestions.append(priority_suggestion)
        
        if request.type in [SuggestionType.CATEGORY, SuggestionType.ALL]:
            category_suggestion = self.suggest_category(title, description)
            suggestions.append(category_suggestion)
        
        if request.type in [SuggestionType.TIME, SuggestionType.ALL]:
            time_suggestion = self.suggest_time(title, request.user_context.get("schedule") if request.user_context else None)
            suggestions.append(time_suggestion)
        
        return AISuggestionResponse(
            suggestions=suggestions,
            user_id=request.user_context.get("user_id") if request.user_context else None
        )
    
    async def get_suggestions_with_gpt(self, request: AISuggestionRequest) -> AISuggestionResponse:
        """
        Get AI-powered suggestions using OpenAI GPT for more sophisticated analysis
        """
        # Prepare context for GPT
        context_parts = []
        
        if request.todo_data:
            context_parts.append(f"Todo: {request.todo_data}")
        
        if request.user_context:
            context_parts.append(f"User context: {request.user_context}")
        
        context = " | ".join(context_parts)
        
        prompt = f"""
        You are an AI assistant providing intelligent suggestions for todo management. 
        Based on the following context, provide suggestions of the requested type.
        
        Context: {context}
        Requested type: {request.type}
        
        Respond with a JSON object in the following format:
        {{
            "suggestions": [
                {{
                    "type": "(priority|category|time)",
                    "value": "suggested value",
                    "confidence": "(number between 0 and 1)",
                    "rationale": "explanation for the suggestion"
                }}
            ]
        }}
        
        JSON Response:
        """
        
        try:
            # Call OpenAI API
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an AI assistant providing intelligent suggestions for todo management. Respond only with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.5
            )
            
            # Extract the response content
            response_text = response.choices[0].message.content.strip()
            
            # Clean up the response if it contains markdown code block markers
            if response_text.startswith("```json"):
                response_text = response_text[7:-3]  # Remove ```json and ```
            elif response_text.startswith("```"):
                response_text = response_text[3:-3]  # Remove ``` and ```
            
            # Parse the JSON response
            result = json.loads(response_text)
            
            # Convert to Suggestion objects
            suggestions = []
            for suggestion_data in result.get("suggestions", []):
                suggestion = Suggestion(
                    type=SuggestionType(suggestion_data["type"]),
                    value=suggestion_data["value"],
                    confidence=suggestion_data["confidence"],
                    rationale=suggestion_data["rationale"]
                )
                suggestions.append(suggestion)
            
            return AISuggestionResponse(
                suggestions=suggestions,
                user_id=request.user_context.get("user_id") if request.user_context else None
            )
            
        except Exception as e:
            print(f"Error getting suggestions with GPT: {e}")
            # Fallback to rule-based suggestions
            return await self.get_suggestions(request)


# Example usage
if __name__ == "__main__":
    import asyncio
    
    async def test_suggestions():
        agent = AIAssistantAgent()
        
        # Test case 1: All suggestions
        request1 = AISuggestionRequest(
            type=SuggestionType.ALL,
            todo_data={
                "title": "Prepare quarterly report",
                "description": "Compile data and create presentation for board meeting",
                "due_date": (datetime.now() + timedelta(days=3)).isoformat()
            },
            user_context={
                "user_id": "user123",
                "schedule": {"morning": ["8-10am"], "afternoon": ["2-4pm"]}
            }
        )
        
        response1 = await agent.get_suggestions_with_gpt(request1)
        print("All suggestions:")
        for suggestion in response1.suggestions:
            print(f"  {suggestion.type}: {suggestion.value} (confidence: {suggestion.confidence}) - {suggestion.rationale}")
        
        print("\n" + "="*50 + "\n")
        
        # Test case 2: Priority only
        request2 = AISuggestionRequest(
            type=SuggestionType.PRIORITY,
            todo_data={
                "title": "Fix critical security bug",
                "description": "Patch vulnerability in user authentication system"
            }
        )
        
        response2 = await agent.get_suggestions_with_gpt(request2)
        print("Priority suggestion:")
        for suggestion in response2.suggestions:
            print(f"  {suggestion.type}: {suggestion.value} (confidence: {suggestion.confidence}) - {suggestion.rationale}")
    
    # Run the test
    asyncio.run(test_suggestions())