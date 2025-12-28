"""
Voice command processing for the Todo Application AI
Implements speech recognition and text-to-speech functionality
"""

import asyncio
import json
import base64
from typing import Dict, Any, Optional
from pydantic import BaseModel
from pydub import AudioSegment
import io
import tempfile
import os
import speech_recognition as sr
from gtts import gTTS
import pygame
from datetime import datetime

# Import the todo agent for processing the transcribed text
from .todo_agent import TodoProcessingAgent


class VoiceCommandRequest(BaseModel):
    """Model for voice command requests"""
    audio_data: str  # base64 encoded audio
    language: str = "en"  # Default to English


class VoiceCommandResponse(BaseModel):
    """Model for voice command responses"""
    transcript: str
    action: str
    todo: Optional[Dict[str, Any]]
    message: str


class VoiceCommandProcessor:
    """
    Processes voice commands by converting speech to text and then using the todo agent
    """
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.todo_agent = TodoProcessingAgent()
        
        # Set energy threshold for silence detection
        self.recognizer.energy_threshold = 400
        
        # Calibrate for ambient noise
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def _convert_base64_to_audio(self, base64_audio: str) -> sr.AudioData:
        """
        Convert base64 encoded audio to AudioData object for recognition
        """
        try:
            # Decode the base64 string
            audio_bytes = base64.b64decode(base64_audio)
            
            # Save to a temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
                temp_file.write(audio_bytes)
                temp_filename = temp_file.name
            
            # Load the audio file and convert to AudioData
            with sr.AudioFile(temp_filename) as source:
                audio_data = self.recognizer.record(source)
            
            # Clean up the temporary file
            os.unlink(temp_filename)
            
            return audio_data
        except Exception as e:
            raise ValueError(f"Could not process audio data: {str(e)}")
    
    def transcribe_audio(self, audio_data: sr.AudioData, language: str = "en") -> str:
        """
        Transcribe audio data to text
        """
        try:
            # Support different languages based on the specification (English/Urdu)
            language_code = "en-US" if language == "en" else "ur-PK"  # Urdu Pakistan
            
            # Use Google Speech Recognition
            text = self.recognizer.recognize_google(audio_data, language=language_code)
            return text
        except sr.UnknownValueError:
            raise ValueError("Speech recognition could not understand the audio")
        except sr.RequestError as e:
            raise ValueError(f"Could not request results from speech recognition service; {str(e)}")
    
    def text_to_speech(self, text: str, language: str = "en", filename: str = "output.mp3") -> str:
        """
        Convert text to speech and save to a file
        """
        try:
            # Create gTTS object
            tts = gTTS(text=text, lang=language, slow=False)
            
            # Save the speech to a temporary file
            tts.save(filename)
            
            return filename
        except Exception as e:
            raise ValueError(f"Could not convert text to speech: {str(e)}")
    
    def play_audio(self, filename: str):
        """
        Play the generated audio file
        """
        try:
            # Initialize pygame mixer
            pygame.mixer.init()
            
            # Load and play the audio file
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
            
            # Wait for the audio to finish playing
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            
            # Clean up
            pygame.mixer.quit()
            
            # Remove the temporary file after playing
            if os.path.exists(filename):
                os.remove(filename)
        except Exception as e:
            raise ValueError(f"Could not play audio: {str(e)}")
    
    async def process_voice_command(self, request: VoiceCommandRequest) -> VoiceCommandResponse:
        """
        Process a voice command request end-to-end
        """
        try:
            # Convert base64 audio to AudioData
            audio_data = self._convert_base64_to_audio(request.audio_data)
            
            # Transcribe the audio to text
            transcript = self.transcribe_audio(audio_data, request.language)
            
            # Process the transcribed text using the todo agent
            processed_command = await self.todo_agent.process_command_with_gpt(transcript, request.language)
            
            # Prepare the response
            response = VoiceCommandResponse(
                transcript=transcript,
                action=processed_command.action.value,
                todo=processed_command.parameters,
                message=f"Command '{transcript}' processed successfully"
            )
            
            return response
        except Exception as e:
            # In case of error, return error response
            return VoiceCommandResponse(
                transcript="",
                action="error",
                todo=None,
                message=f"Error processing voice command: {str(e)}"
            )
    
    async def process_text_command(self, text: str, language: str = "en") -> VoiceCommandResponse:
        """
        Process a text command (useful for testing or when audio isn't available)
        """
        try:
            # Process the text command using the todo agent
            processed_command = await self.todo_agent.process_command_with_gpt(text, language)
            
            # Prepare the response
            response = VoiceCommandResponse(
                transcript=text,
                action=processed_command.action.value,
                todo=processed_command.parameters,
                message=f"Command '{text}' processed successfully"
            )
            
            return response
        except Exception as e:
            return VoiceCommandResponse(
                transcript=text,
                action="error",
                todo=None,
                message=f"Error processing text command: {str(e)}"
            )
    
    async def generate_voice_response(self, text: str, language: str = "en") -> str:
        """
        Generate a voice response for the user
        """
        # Create a temporary filename
        temp_filename = f"temp_response_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
        
        try:
            # Convert text to speech
            audio_file = self.text_to_speech(text, language, temp_filename)
            
            # Play the audio
            self.play_audio(audio_file)
            
            return "Voice response played successfully"
        except Exception as e:
            # Clean up the temporary file in case of error
            if os.path.exists(temp_filename):
                os.remove(temp_filename)
            raise e


# Voice command API handler that can be integrated with FastAPI
class VoiceCommandAPIHandler:
    """
    API handler for voice commands that can be integrated with the FastAPI backend
    """
    
    def __init__(self):
        self.processor = VoiceCommandProcessor()
    
    async def handle_voice_command(self, request: VoiceCommandRequest) -> VoiceCommandResponse:
        """
        Handle a voice command request from the API
        """
        return await self.processor.process_voice_command(request)
    
    async def handle_text_command(self, text: str, language: str = "en") -> VoiceCommandResponse:
        """
        Handle a text command request from the API (for testing or fallback)
        """
        return await self.processor.process_text_command(text, language)


# Example usage
async def main():
    # Create the voice processor
    processor = VoiceCommandProcessor()
    
    # Test with a text command (since we don't have actual audio in this example)
    print("Testing with text command:")
    
    response = await processor.process_text_command(
        "Add a high priority task to buy groceries tomorrow", 
        language="en"
    )
    
    print(f"Transcript: {response.transcript}")
    print(f"Action: {response.action}")
    print(f"Todo: {response.todo}")
    print(f"Message: {response.message}")
    
    # Generate a voice response
    await processor.generate_voice_response(
        f"I've created a {response.todo.get('priority', 'medium')} priority task for {response.todo.get('title', 'your request')}", 
        language="en"
    )


if __name__ == "__main__":
    asyncio.run(main())