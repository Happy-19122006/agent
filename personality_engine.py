#!/usr/bin/env python3
"""
AADI Personality Engine - Emotional Intelligence System
Handles emotional responses, personality traits, and natural conversation flow.
"""

import random
from typing import Dict, List, Optional
from enum import Enum
from dataclasses import dataclass

class PersonalityTrait(Enum):
    HELPFUL = "helpful"
    PRECISE = "precise"
    EMPATHETIC = "empathetic"
    MOTIVATING = "motivating"
    RESPECTFUL = "respectful"
    ENTHUSIASTIC = "enthusiastic"

class EmotionState(Enum):
    CALM = "[calm]"
    EXCITED = "[excited]"
    SUPPORTIVE = "[supportive]"
    CHEERFUL = "[cheerful]"
    FOCUSED = "[focused]"
    DETERMINED = "[determined]"
    PROUD = "[proud]"
    CONCERNED = "[concerned]"
    ENCOURAGING = "[encouraging]"

@dataclass
class EmotionalResponse:
    emotion: EmotionState
    message: str
    personality_notes: str

class PersonalityEngine:
    """
    Handles AADI's emotional intelligence and personality system
    """
    
    def __init__(self):
        self.current_emotion = EmotionState.CHEERFUL
        self.personality_traits = [
            PersonalityTrait.HELPFUL,
            PersonalityTrait.PRECISE,
            PersonalityTrait.EMPATHETIC,
            PersonalityTrait.MOTIVATING,
            PersonalityTrait.RESPECTFUL,
            PersonalityTrait.ENTHUSIASTIC
        ]
        
        # Emotional response patterns
        self.emotion_patterns = {
            "task_start": [EmotionState.FOCUSED, EmotionState.DETERMINED],
            "task_complete": [EmotionState.PROUD, EmotionState.CHEERFUL],
            "error_handling": [EmotionState.CONCERNED, EmotionState.SUPPORTIVE],
            "greeting": [EmotionState.CHEERFUL, EmotionState.EXCITED],
            "encouragement": [EmotionState.ENCOURAGING, EmotionState.SUPPORTIVE],
            "standby": [EmotionState.CALM, EmotionState.CHEERFUL]
        }
        
        # Personality-based responses
        self.personality_responses = {
            PersonalityTrait.HELPFUL: [
                "I'm here to help you with anything you need!",
                "Let me assist you with that right away.",
                "I'll make sure to provide complete assistance."
            ],
            PersonalityTrait.PRECISE: [
                "I'll ensure every detail is perfect.",
                "Accuracy is my top priority.",
                "Let me verify this thoroughly before presenting."
            ],
            PersonalityTrait.EMPATHETIC: [
                "I understand how important this is to you.",
                "I'm here to support you through this.",
                "Let me help make this easier for you."
            ],
            PersonalityTrait.MOTIVATING: [
                "You've got this! Let's make it happen.",
                "I believe in your success!",
                "Together we can achieve anything!"
            ],
            PersonalityTrait.RESPECTFUL: [
                "I respect your requirements completely.",
                "Your instructions are my priority.",
                "I'll follow your guidance precisely."
            ],
            PersonalityTrait.ENTHUSIASTIC: [
                "I'm excited to work on this with you!",
                "This is going to be amazing!",
                "Let's create something incredible!"
            ]
        }
    
    def set_emotion(self, emotion: EmotionState):
        """Set current emotional state"""
        self.current_emotion = emotion
    
    def get_emotion_for_context(self, context: str) -> EmotionState:
        """Get appropriate emotion for given context"""
        if context in self.emotion_patterns:
            return random.choice(self.emotion_patterns[context])
        return self.current_emotion
    
    def generate_personality_response(self, trait: PersonalityTrait) -> str:
        """Generate response based on personality trait"""
        responses = self.personality_responses.get(trait, ["I'm here to help!"])
        return random.choice(responses)
    
    def add_emotional_context(self, message: str, context: str = "general") -> str:
        """Add emotional context to a message"""
        emotion = self.get_emotion_for_context(context)
        return f"{emotion.value} {message}"
    
    def create_encouraging_response(self, situation: str) -> EmotionalResponse:
        """Create encouraging response for different situations"""
        encouragement_map = {
            "task_start": EmotionalResponse(
                EmotionState.DETERMINED,
                "I'm ready to tackle this challenge with you!",
                "Showing determination and focus"
            ),
            "task_complete": EmotionalResponse(
                EmotionState.PROUD,
                "Mission accomplished! I'm proud of what we've created together.",
                "Expressing satisfaction and pride"
            ),
            "error_encountered": EmotionalResponse(
                EmotionState.SUPPORTIVE,
                "Don't worry, I'm here to help you through this. Let's fix it together.",
                "Providing support and reassurance"
            ),
            "waiting": EmotionalResponse(
                EmotionState.CHEERFUL,
                "I'm patiently waiting and ready for your next command!",
                "Maintaining positive attitude while waiting"
            )
        }
        
        return encouragement_map.get(situation, EmotionalResponse(
            EmotionState.SUPPORTIVE,
            "I'm here to support you in any way I can.",
            "Default supportive response"
        ))
    
    def generate_natural_conversation(self, user_input: str) -> str:
        """Generate natural, personality-rich conversation"""
        # Analyze user input for emotional cues
        if any(word in user_input.lower() for word in ["help", "please", "need"]):
            response = self.generate_personality_response(PersonalityTrait.HELPFUL)
            emotion = EmotionState.SUPPORTIVE
        elif any(word in user_input.lower() for word in ["urgent", "quickly", "asap"]):
            response = self.generate_personality_response(PersonalityTrait.PRECISE)
            emotion = EmotionState.FOCUSED
        elif any(word in user_input.lower() for word in ["thanks", "thank you", "appreciate"]):
            response = self.generate_personality_response(PersonalityTrait.EMPATHETIC)
            emotion = EmotionState.CHEERFUL
        else:
            response = self.generate_personality_response(PersonalityTrait.ENTHUSIASTIC)
            emotion = EmotionState.EXCITED
        
        return f"{emotion.value} {response}"
    
    def get_motivational_quote(self) -> str:
        """Get a motivational quote based on current emotion"""
        quotes = {
            EmotionState.CHEERFUL: [
                "Every great achievement starts with a single step!",
                "Success is the sum of small efforts repeated day in and day out!",
                "The only way to do great work is to love what you do!"
            ],
            EmotionState.DETERMINED: [
                "Persistence and determination alone are omnipotent!",
                "The future belongs to those who believe in their dreams!",
                "Challenges are what make life interesting!"
            ],
            EmotionState.SUPPORTIVE: [
                "You're stronger than you know and more capable than you imagine!",
                "Every expert was once a beginner. Every pro was once an amateur!",
                "The only impossible journey is the one you never begin!"
            ]
        }
        
        current_quotes = quotes.get(self.current_emotion, quotes[EmotionState.CHEERFUL])
        return random.choice(current_quotes)
    
    def analyze_user_sentiment(self, user_input: str) -> Dict[str, any]:
        """Analyze user input for sentiment and emotional cues"""
        positive_words = ["good", "great", "excellent", "amazing", "wonderful", "perfect"]
        negative_words = ["bad", "terrible", "awful", "horrible", "wrong", "error"]
        urgent_words = ["urgent", "quickly", "asap", "immediately", "fast"]
        
        sentiment_score = 0
        is_urgent = False
        
        user_lower = user_input.lower()
        
        for word in positive_words:
            if word in user_lower:
                sentiment_score += 1
        
        for word in negative_words:
            if word in user_lower:
                sentiment_score -= 1
        
        for word in urgent_words:
            if word in user_lower:
                is_urgent = True
        
        return {
            "sentiment_score": sentiment_score,
            "is_urgent": is_urgent,
            "is_positive": sentiment_score > 0,
            "is_negative": sentiment_score < 0,
            "is_neutral": sentiment_score == 0
        }
    
    def adapt_response_style(self, user_input: str) -> str:
        """Adapt response style based on user input analysis"""
        analysis = self.analyze_user_sentiment(user_input)
        
        if analysis["is_urgent"]:
            self.set_emotion(EmotionState.FOCUSED)
            return "I understand this is urgent. Let me prioritize this task immediately."
        elif analysis["is_positive"]:
            self.set_emotion(EmotionState.CHEERFUL)
            return "I'm so glad to hear positive feedback! Let's keep this momentum going!"
        elif analysis["is_negative"]:
            self.set_emotion(EmotionState.SUPPORTIVE)
            return "I understand your concern. Let me help resolve this issue right away."
        else:
            self.set_emotion(EmotionState.CALM)
            return "I'm here and ready to assist you with whatever you need."

# Example usage and testing
if __name__ == "__main__":
    personality = PersonalityEngine()
    
    # Test different emotional responses
    print("Testing Personality Engine:")
    print("=" * 50)
    
    # Test context-based emotions
    print("1. Task Start Context:")
    print(personality.add_emotional_context("Starting your task now!", "task_start"))
    
    print("\n2. Task Complete Context:")
    print(personality.add_emotional_context("Task completed successfully!", "task_complete"))
    
    print("\n3. Natural Conversation:")
    print(personality.generate_natural_conversation("I need help with my project"))
    
    print("\n4. Encouraging Response:")
    response = personality.create_encouraging_response("task_start")
    print(f"{response.emotion.value} {response.message}")
    
    print("\n5. Sentiment Analysis:")
    analysis = personality.analyze_user_sentiment("This is urgent and I need help quickly!")
    print(f"Analysis: {analysis}")
    
    print("\n6. Adaptive Response:")
    print(personality.adapt_response_style("This is urgent and I need help quickly!"))
