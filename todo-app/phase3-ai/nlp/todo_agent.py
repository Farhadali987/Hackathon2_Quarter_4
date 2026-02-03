"""
AI Agent for processing natural language todo commands
Implements the Todo Processing Agent specification from the project requirements
"""

import asyncio
import json
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta
from enum import Enum
from pydantic import BaseModel, Field
import openai
from dotenv import load_dotenv
import os
import re
from deep_translator import GoogleTranslator
import nltk
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

# Conditionally import spaCy if available
try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    spacy = None
    SPACY_AVAILABLE = False

# Load environment variables
load_dotenv()

# Initialize OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

# Initialize spaCy for English if available
if SPACY_AVAILABLE:
    try:
        nlp = spacy.load("en_core_web_sm")
    except OSError:
        print("spaCy model not found. Please install with: python -m spacy download en_core_web_sm")
        nlp = None
else:
    nlp = None

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')


class TodoPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TodoStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    COMPLETED = "completed"


class CommandAction(str, Enum):
    CREATE = "create"
    UPDATE = "update"
    COMPLETE = "complete"
    DELETE = "delete"
    SEARCH = "search"
    LIST = "list"


class ProcessedCommand(BaseModel):
    """Model for the processed command result"""
    action: CommandAction
    parameters: Dict[str, Any] = Field(default_factory=dict)
    confidence: float = 1.0
    explanation: str = ""


class TodoProcessingAgent:
    """
    AI agent that processes natural language commands to create, update, complete, or delete todos
    """
    
    def __init__(self):
        self.priority_keywords = {
            "low": ["low", "not urgent", "whenever", "whenever possible", "low priority"],
            "medium": ["medium", "normal", "regular", "standard", "should do"],
            "high": ["high", "important", "urgent", "asap", "immediately", "critical", "crucial", "must", "need to"],
            "urgent": ["urgent", "asap", "immediately", "right now", "emergency", "crisis", "critical", "crucial", "hurry"]
        }
        
        self.status_keywords = {
            "completed": ["done", "finished", "completed", "marked", "complete"],
            "pending": ["not done", "not finished", "pending", "incomplete", "todo"]
        }
        
        # Common action verbs
        self.create_verbs = ["add", "create", "make", "new", "set up", "establish", "put in", "enter"]
        self.update_verbs = ["update", "change", "modify", "edit", "adjust", "revise", "alter"]
        self.complete_verbs = ["complete", "finish", "done", "mark", "check off"]
        self.delete_verbs = ["delete", "remove", "erase", "cancel", "eliminate", "get rid of"]
        self.search_verbs = ["find", "search", "look for", "show me", "display", "list", "get"]
        
        # Date/time expressions
        self.date_patterns = {
            "today": ["today", "today's", "now", "immediately"],
            "tomorrow": ["tomorrow", "tomorrow's"],
            "this week": ["this week", "by end of week", "before weekend"],
            "next week": ["next week", "in a week", "week from now"],
            "this weekend": ["this weekend", "weekend", "on weekend"],
            "specific date": [r"\b\d{1,2}/\d{1,2}/\d{2,4}\b", r"\b\d{4}-\d{2}-\d{2}\b"]  # Date patterns
        }
    
    def detect_language(self, text: str) -> str:
        """
        Detect the language of the input text
        """
        # Simple language detection based on character sets
        # This is a basic implementation; in production, use a proper language detection tool
        if any(ord(char) > 127 for char in text):
            # Check for Arabic/Persian characters (Urdu uses Arabic script)
            arabic_count = sum(1 for char in text if 0x0600 <= ord(char) <= 0x06FF)
            if arabic_count > len(text) * 0.3:  # If more than 30% are Arabic characters
                return "ur"
        return "en"
    
    def translate_to_english(self, text: str, source_lang: str = "ur") -> str:
        """
        Translate text from source language to English
        """
        try:
            if source_lang == "ur":
                return GoogleTranslator(source=source_lang, target="en").translate(text)
            return text
        except Exception as e:
            print(f"Translation error: {e}")
            return text  # Return original if translation fails
    
    def extract_title(self, text: str) -> Optional[str]:
        """
        Extract the todo title from the command text
        """
        # Remove common verbs and phrases to isolate the title
        text_lower = text.lower()
        
        # Remove action verbs
        for verb in self.create_verbs + self.update_verbs + self.complete_verbs + self.delete_verbs + self.search_verbs:
            text_lower = text_lower.replace(verb, "")
        
        # Remove priority indicators
        for priority, keywords in self.priority_keywords.items():
            for keyword in keywords:
                text_lower = text_lower.replace(keyword, "")
        
        # Remove date/time phrases
        for period, phrases in self.date_patterns.items():
            if period != "specific date":  # Don't remove specific dates
                for phrase in phrases:
                    text_lower = text_lower.replace(phrase, "")
        
        # Clean up and extract title
        title = text_lower.strip()
        title = re.sub(r'\s+', ' ', title)  # Remove extra spaces
        title = title.strip(" ,.!-")
        
        return title if title else None
    
    def extract_priority(self, text: str) -> Optional[str]:
        """
        Extract priority from the command text
        """
        text_lower = text.lower()
        
        for priority, keywords in self.priority_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    return priority
        
        return None
    
    def extract_date(self, text: str) -> Optional[datetime]:
        """
        Extract due date from the command text
        """
        text_lower = text.lower()
        
        # Check for specific date patterns first
        for pattern in self.date_patterns["specific date"]:
            matches = re.findall(pattern, text)
            if matches:
                try:
                    # Try different date formats
                    for match in matches:
                        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%d/%m/%Y", "%d/%m/%y"):
                            try:
                                return datetime.strptime(match, fmt)
                            except ValueError:
                                continue
                except:
                    pass
        
        # Check for relative time expressions
        if any(phrase in text_lower for phrase in self.date_patterns["today"]):
            return datetime.now().replace(hour=23, minute=59, second=59, microsecond=0)
        
        if any(phrase in text_lower for phrase in self.date_patterns["tomorrow"]):
            return (datetime.now() + timedelta(days=1)).replace(hour=23, minute=59, second=59, microsecond=0)
        
        if any(phrase in text_lower for phrase in self.date_patterns["this week"]):
            # Return end of current week (Sunday)
            today = datetime.now()
            days_until_sunday = (6 - today.weekday()) % 7
            return (today + timedelta(days=days_until_sunday)).replace(hour=23, minute=59, second=59, microsecond=0)
        
        if any(phrase in text_lower for phrase in self.date_patterns["next week"]):
            # Return end of next week (Sunday)
            today = datetime.now()
            days_until_next_sunday = (13 - today.weekday()) % 7
            return (today + timedelta(days=days_until_next_sunday)).replace(hour=23, minute=59, second=59, microsecond=0)
        
        if any(phrase in text_lower for phrase in self.date_patterns["this weekend"]):
            # Return this Saturday
            today = datetime.now()
            days_until_saturday = (5 - today.weekday()) % 7
            return (today + timedelta(days=days_until_saturday)).replace(hour=23, minute=59, second=59, microsecond=0)
        
        # Use NLP to extract dates
        if nlp:
            doc = nlp(text)
            for ent in doc.ents:
                if ent.label_ == "DATE":
                    try:
                        # This is a basic approach - in a real implementation, 
                        # you'd need more sophisticated date parsing
                        return datetime.strptime(ent.text, "%Y-%m-%d")  # Simplified for example
                    except:
                        # If direct parsing fails, try to find relative dates in the entity
                        pass
        
        return None
    
    def extract_tags(self, text: str) -> List[str]:
        """
        Extract tags from the command text
        """
        # Look for #tag patterns or words labeled as categories
        tags = []
        
        # Find #tag patterns
        hashtag_pattern = r'#(\w+)'
        hashtags = re.findall(hashtag_pattern, text)
        tags.extend([tag.lower() for tag in hashtags])
        
        # Use NLP to identify potential category nouns
        if nlp:
            doc = nlp(text)
            for token in doc:
                # Look for nouns that might represent categories
                if token.pos_ in ["NOUN", "PROPN"] and len(token.text) > 2:
                    # Avoid common nouns that are not categories
                    if token.text.lower() not in ["i", "you", "todo", "task", "work", "day", "time", "date"]:
                        tags.append(token.lemma_.lower())
        
        # Remove duplicates while preserving order
        unique_tags = []
        for tag in tags:
            if tag not in unique_tags and len(unique_tags) < 10:  # Max 10 tags
                unique_tags.append(tag)
        
        return unique_tags[:10]  # Limit to 10 tags
    
    def determine_action(self, text: str) -> CommandAction:
        """
        Determine the action to perform based on the command text
        """
        text_lower = text.lower()
        
        # Check for create actions
        for verb in self.create_verbs:
            if verb in text_lower:
                return CommandAction.CREATE
        
        # Check for update actions
        for verb in self.update_verbs:
            if verb in text_lower:
                return CommandAction.UPDATE
        
        # Check for complete actions
        for verb in self.complete_verbs:
            if verb in text_lower:
                return CommandAction.COMPLETE
        
        # Check for delete actions
        for verb in self.delete_verbs:
            if verb in text_lower:
                return CommandAction.DELETE
        
        # Check for search/list actions
        for verb in self.search_verbs:
            if verb in text_lower:
                return CommandAction.SEARCH
        
        # Default to create for commands that don't clearly indicate other actions
        return CommandAction.CREATE
    
    def process_command(self, command: str, language: str = "en") -> ProcessedCommand:
        """
        Process a natural language command and return structured data
        """
        original_command = command
        
        # Detect language if not specified
        if language == "auto":
            language = self.detect_language(command)
        
        # Translate non-English commands to English for processing
        if language != "en":
            command = self.translate_to_english(command, language)
        
        # Determine the action
        action = self.determine_action(command)
        
        # Initialize parameters
        params = {}
        
        if action in [CommandAction.CREATE, CommandAction.UPDATE]:
            # Extract title
            title = self.extract_title(command)
            if title:
                params["title"] = title
            
            # Extract priority
            priority = self.extract_priority(command)
            if priority:
                params["priority"] = priority
            
            # Extract due date
            due_date = self.extract_date(command)
            if due_date:
                params["due_date"] = due_date.isoformat()
            
            # Extract tags
            tags = self.extract_tags(command)
            if tags:
                params["tags"] = tags
        
        elif action == CommandAction.COMPLETE:
            # For complete, we might need to identify which todo to complete
            # This would require additional context like todo ID or title
            pass
        
        elif action in [CommandAction.SEARCH, CommandAction.LIST]:
            # Extract search terms
            search_terms = self.extract_title(command)
            if search_terms:
                params["search"] = search_terms
        
        # Create the processed command object
        processed_command = ProcessedCommand(
            action=action,
            parameters=params,
            confidence=0.85,  # This would be calculated based on NLP confidence in a real implementation
            explanation=f"Processed command '{original_command}' in {language} language"
        )
        
        return processed_command

    async def process_command_with_gpt(self, command: str, language: str = "en") -> ProcessedCommand:
        """
        Process command using OpenAI GPT for more sophisticated understanding
        """
        # Detect and translate if needed
        if language != "en":
            command = self.translate_to_english(command, language)
        
        # Prepare the prompt for GPT
        prompt = f"""
        You are a todo command parser. Parse the following natural language command and return a JSON object with the following structure:
        
        {{
            "action": "(create|update|complete|delete|search|list)",
            "parameters": {{
                "title": "(optional, string)",
                "description": "(optional, string)",
                "priority": "(optional, low|medium|high|urgent)",
                "due_date": "(optional, ISO 8601 date string)",
                "tags": "(optional, array of strings)",
                "id": "(optional, string for update/delete/complete)"
            }},
            "confidence": "(number between 0 and 1)",
            "explanation": "(string explaining the decision)"
        }}
        
        Command: {command}
        
        JSON Response:
        """
        
        try:
            # Call OpenAI API
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a todo command parser that responds only with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.3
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
            
            # Validate and create ProcessedCommand object
            action = CommandAction(result.get("action", "create"))
            parameters = result.get("parameters", {})
            confidence = result.get("confidence", 0.8)
            explanation = result.get("explanation", "Parsed using GPT")
            
            return ProcessedCommand(
                action=action,
                parameters=parameters,
                confidence=confidence,
                explanation=explanation
            )
            
        except Exception as e:
            print(f"Error processing command with GPT: {e}")
            # Fallback to rule-based processing
            return self.process_command(command, language)


# Example usage
if __name__ == "__main__":
    agent = TodoProcessingAgent()
    
    # Test commands
    test_commands = [
        "Add a high priority task to buy groceries tomorrow",
        "Create a new todo to finish the report by Friday",
        "Mark the meeting with John as completed",
        "Find all urgent tasks",
        "Update the project deadline to next Monday"
    ]
    
    for cmd in test_commands:
        result = agent.process_command(cmd)
        print(f"Command: {cmd}")
        print(f"Action: {result.action}")
        print(f"Parameters: {result.parameters}")
        print(f"Confidence: {result.confidence}")
        print(f"Explanation: {result.explanation}")
        print("-" * 50)