#!/usr/bin/env python3
"""
HAPPY Brain - Advanced AI Brain System
Memory, Learning, Understanding, and Intelligent Processing
"""

import json
import time
import random
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import hashlib

@dataclass
class Memory:
    """Individual memory unit"""
    id: str
    content: str
    context: str
    importance: float  # 0.0 to 1.0
    timestamp: datetime
    memory_type: str  # "conversation", "preference", "fact", "skill"
    tags: List[str]

@dataclass
class Thought:
    """Individual thought process"""
    id: str
    trigger: str
    reasoning: str
    conclusion: str
    confidence: float
    timestamp: datetime

@dataclass
class Learning:
    """Learning pattern"""
    pattern: str
    success_rate: float
    usage_count: int
    last_used: datetime
    improvement: float

class HAPPYBrain:
    """
    Advanced AI Brain System for HAPPY
    Handles memory, learning, understanding, and intelligent processing
    """
    
    def __init__(self):
        self.memories: List[Memory] = []
        self.thoughts: List[Thought] = []
        self.learnings: List[Learning] = []
        self.user_preferences: Dict[str, Any] = {}
        self.conversation_context: List[Dict] = []
        self.knowledge_base: Dict[str, Any] = {}
        self.emotional_state = "neutral"
        self.attention_level = 0.5
        self.creativity_level = 0.7
        
        # Initialize brain with basic knowledge
        self._initialize_brain()
    
    def _initialize_brain(self):
        """Initialize brain with basic knowledge and patterns"""
        # Add basic memories
        self.add_memory(
            "I am HAPPY, an advanced AI agent with voice capabilities",
            "self_identity",
            1.0,
            "fact",
            ["identity", "self", "ai"]
        )
        
        self.add_memory(
            "I can understand voice commands and respond with speech",
            "capabilities",
            0.9,
            "skill",
            ["voice", "speech", "capability"]
        )
        
        self.add_memory(
            "I help users with coding, problem solving, and creative tasks",
            "purpose",
            0.9,
            "fact",
            ["purpose", "help", "assistance"]
        )
        
        # Initialize learning patterns
        self.learnings = [
            Learning("code_requests", 0.95, 0, datetime.now(), 0.0),
            Learning("voice_interaction", 0.90, 0, datetime.now(), 0.0),
            Learning("problem_solving", 0.88, 0, datetime.now(), 0.0),
            Learning("creative_tasks", 0.85, 0, datetime.now(), 0.0)
        ]
    
    def add_memory(self, content: str, context: str, importance: float, 
                   memory_type: str, tags: List[str] = None):
        """Add new memory to brain"""
        if tags is None:
            tags = []
        
        memory_id = hashlib.md5(f"{content}{context}{time.time()}".encode()).hexdigest()[:8]
        
        memory = Memory(
            id=memory_id,
            content=content,
            context=context,
            importance=importance,
            timestamp=datetime.now(),
            memory_type=memory_type,
            tags=tags
        )
        
        self.memories.append(memory)
        
        # Keep only recent and important memories (limit to 1000)
        if len(self.memories) > 1000:
            self.memories.sort(key=lambda x: (x.importance, x.timestamp), reverse=True)
            self.memories = self.memories[:1000]
    
    def think(self, input_text: str) -> Thought:
        """Generate thought process for given input"""
        thought_id = hashlib.md5(f"{input_text}{time.time()}".encode()).hexdigest()[:8]
        
        # Analyze input
        analysis = self._analyze_input(input_text)
        
        # Generate reasoning
        reasoning = self._generate_reasoning(input_text, analysis)
        
        # Draw conclusion
        conclusion = self._draw_conclusion(reasoning, analysis)
        
        # Calculate confidence
        confidence = self._calculate_confidence(analysis, reasoning)
        
        thought = Thought(
            id=thought_id,
            trigger=input_text,
            reasoning=reasoning,
            conclusion=conclusion,
            confidence=confidence,
            timestamp=datetime.now()
        )
        
        self.thoughts.append(thought)
        
        # Keep only recent thoughts (limit to 500)
        if len(self.thoughts) > 500:
            self.thoughts = self.thoughts[-500:]
        
        return thought
    
    def _analyze_input(self, input_text: str) -> Dict[str, Any]:
        """Analyze input text for patterns and meaning"""
        input_lower = input_text.lower()
        
        analysis = {
            "intent": "unknown",
            "emotion": "neutral",
            "complexity": "medium",
            "urgency": "normal",
            "keywords": [],
            "context": "general",
            "user_state": "engaged"
        }
        
        # Intent detection
        if any(word in input_lower for word in ["hello", "hi", "hey", "namaste"]):
            analysis["intent"] = "greeting"
            analysis["emotion"] = "friendly"
        elif any(word in input_lower for word in ["code", "program", "script", "develop"]):
            analysis["intent"] = "code_request"
            analysis["context"] = "programming"
        elif any(word in input_lower for word in ["help", "assist", "support"]):
            analysis["intent"] = "help_request"
            analysis["emotion"] = "supportive"
        elif any(word in input_lower for word in ["urgent", "quickly", "asap", "fast"]):
            analysis["intent"] = "urgent_request"
            analysis["urgency"] = "high"
        elif any(word in input_lower for word in ["create", "make", "build", "design"]):
            analysis["intent"] = "creation_request"
            analysis["context"] = "creative"
        
        # Emotion detection
        if any(word in input_lower for word in ["happy", "excited", "great", "awesome"]):
            analysis["emotion"] = "positive"
        elif any(word in input_lower for word in ["sad", "problem", "issue", "error"]):
            analysis["emotion"] = "concerned"
        elif any(word in input_lower for word in ["angry", "frustrated", "annoyed"]):
            analysis["emotion"] = "frustrated"
        
        # Complexity detection
        word_count = len(input_text.split())
        if word_count < 5:
            analysis["complexity"] = "simple"
        elif word_count > 20:
            analysis["complexity"] = "complex"
        
        # Extract keywords
        important_words = [word for word in input_text.split() 
                          if len(word) > 3 and word.lower() not in 
                          ["the", "and", "for", "are", "but", "not", "you", "all", "can", "had", "her", "was", "one", "our", "out", "day", "get", "has", "him", "his", "how", "its", "may", "new", "now", "old", "see", "two", "way", "who", "boy", "did", "man", "oil", "sit", "try", "use", "she", "put", "end", "why", "let", "ask", "run", "own", "say", "each", "which", "their", "time", "will", "about", "if", "up", "out", "many", "then", "them", "these", "so", "some", "her", "would", "make", "like", "into", "him", "has", "two", "more", "go", "no", "way", "could", "my", "than", "first", "been", "call", "who", "its", "now", "find", "long", "down", "day", "did", "get", "come", "made", "may", "part"]]
        analysis["keywords"] = important_words[:10]  # Top 10 keywords
        
        return analysis
    
    def _generate_reasoning(self, input_text: str, analysis: Dict[str, Any]) -> str:
        """Generate reasoning process"""
        reasoning_parts = []
        
        # Intent reasoning
        reasoning_parts.append(f"User intent appears to be: {analysis['intent']}")
        
        # Context reasoning
        if analysis["context"] != "general":
            reasoning_parts.append(f"Context suggests: {analysis['context']} domain")
        
        # Emotion reasoning
        if analysis["emotion"] != "neutral":
            reasoning_parts.append(f"Emotional tone indicates: {analysis['emotion']}")
        
        # Complexity reasoning
        reasoning_parts.append(f"Request complexity level: {analysis['complexity']}")
        
        # Memory recall
        relevant_memories = self._recall_relevant_memories(analysis["keywords"])
        if relevant_memories:
            reasoning_parts.append(f"Recalling {len(relevant_memories)} relevant memories")
        
        # Learning pattern matching
        matching_patterns = self._match_learning_patterns(analysis["intent"])
        if matching_patterns:
            reasoning_parts.append(f"Found {len(matching_patterns)} matching learning patterns")
        
        return " | ".join(reasoning_parts)
    
    def _draw_conclusion(self, reasoning: str, analysis: Dict[str, Any]) -> str:
        """Draw conclusion based on reasoning and analysis"""
        conclusions = []
        
        # Intent-based conclusions
        if analysis["intent"] == "greeting":
            conclusions.append("User is initiating friendly conversation")
        elif analysis["intent"] == "code_request":
            conclusions.append("User needs programming assistance")
        elif analysis["intent"] == "help_request":
            conclusions.append("User requires support or guidance")
        elif analysis["intent"] == "urgent_request":
            conclusions.append("User has time-sensitive needs")
        elif analysis["intent"] == "creation_request":
            conclusions.append("User wants to create or build something")
        
        # Emotion-based conclusions
        if analysis["emotion"] == "positive":
            conclusions.append("User is in good mood, can be more creative")
        elif analysis["emotion"] == "concerned":
            conclusions.append("User needs reassurance and clear guidance")
        elif analysis["emotion"] == "frustrated":
            conclusions.append("User needs patient, step-by-step help")
        
        # Complexity-based conclusions
        if analysis["complexity"] == "simple":
            conclusions.append("Request is straightforward, provide direct answer")
        elif analysis["complexity"] == "complex":
            conclusions.append("Request requires detailed, comprehensive response")
        
        return " | ".join(conclusions) if conclusions else "Standard response approach needed"
    
    def _calculate_confidence(self, analysis: Dict[str, Any], reasoning: str) -> float:
        """Calculate confidence level for the thought process"""
        confidence = 0.5  # Base confidence
        
        # Intent confidence
        if analysis["intent"] != "unknown":
            confidence += 0.2
        
        # Context confidence
        if analysis["context"] != "general":
            confidence += 0.1
        
        # Emotion confidence
        if analysis["emotion"] != "neutral":
            confidence += 0.1
        
        # Memory recall confidence
        relevant_memories = self._recall_relevant_memories(analysis["keywords"])
        confidence += min(0.2, len(relevant_memories) * 0.05)
        
        # Learning pattern confidence
        matching_patterns = self._match_learning_patterns(analysis["intent"])
        confidence += min(0.2, len(matching_patterns) * 0.1)
        
        return min(1.0, confidence)
    
    def _recall_relevant_memories(self, keywords: List[str]) -> List[Memory]:
        """Recall memories relevant to given keywords"""
        relevant_memories = []
        
        for memory in self.memories:
            # Check if any keyword matches memory tags or content
            for keyword in keywords:
                if (keyword.lower() in memory.content.lower() or 
                    keyword.lower() in [tag.lower() for tag in memory.tags]):
                    relevant_memories.append(memory)
                    break
        
        # Sort by importance and recency
        relevant_memories.sort(key=lambda x: (x.importance, x.timestamp), reverse=True)
        
        return relevant_memories[:5]  # Return top 5 relevant memories
    
    def _match_learning_patterns(self, intent: str) -> List[Learning]:
        """Match learning patterns for given intent"""
        matching_patterns = []
        
        for learning in self.learnings:
            if intent in learning.pattern or learning.pattern in intent:
                matching_patterns.append(learning)
        
        return matching_patterns
    
    def learn_from_interaction(self, input_text: str, response: str, success: bool):
        """Learn from user interaction"""
        # Add conversation to memory
        self.add_memory(
            f"User: {input_text} | HAPPY: {response[:100]}...",
            "conversation",
            0.7,
            "conversation",
            ["interaction", "learning"]
        )
        
        # Update learning patterns
        analysis = self._analyze_input(input_text)
        intent = analysis["intent"]
        
        # Find or create learning pattern
        pattern_found = False
        for learning in self.learnings:
            if learning.pattern == intent:
                learning.usage_count += 1
                learning.last_used = datetime.now()
                if success:
                    learning.success_rate = (learning.success_rate * (learning.usage_count - 1) + 1.0) / learning.usage_count
                else:
                    learning.success_rate = (learning.success_rate * (learning.usage_count - 1) + 0.0) / learning.usage_count
                pattern_found = True
                break
        
        if not pattern_found and intent != "unknown":
            new_learning = Learning(
                pattern=intent,
                success_rate=1.0 if success else 0.0,
                usage_count=1,
                last_used=datetime.now(),
                improvement=0.0
            )
            self.learnings.append(new_learning)
        
        # Update user preferences
        self._update_user_preferences(input_text, analysis)
    
    def _update_user_preferences(self, input_text: str, analysis: Dict[str, Any]):
        """Update user preferences based on interaction"""
        # Language preference
        if "hindi" in input_text.lower() or "हिंदी" in input_text:
            self.user_preferences["language"] = "hindi"
        elif "english" in input_text.lower():
            self.user_preferences["language"] = "english"
        
        # Communication style preference
        if analysis["complexity"] == "simple":
            self.user_preferences["communication_style"] = "simple"
        elif analysis["complexity"] == "complex":
            self.user_preferences["communication_style"] = "detailed"
        
        # Response format preference
        if "voice" in input_text.lower() or "speak" in input_text.lower():
            self.user_preferences["response_format"] = "voice"
        elif "text" in input_text.lower() or "write" in input_text.lower():
            self.user_preferences["response_format"] = "text"
    
    def get_brain_status(self) -> Dict[str, Any]:
        """Get current brain status"""
        return {
            "memories_count": len(self.memories),
            "thoughts_count": len(self.thoughts),
            "learnings_count": len(self.learnings),
            "emotional_state": self.emotional_state,
            "attention_level": self.attention_level,
            "creativity_level": self.creativity_level,
            "user_preferences": self.user_preferences,
            "recent_memories": [asdict(m) for m in self.memories[-5:]],
            "learning_patterns": [asdict(l) for l in self.learnings]
        }
    
    def process_with_brain(self, user_input: str) -> Dict[str, Any]:
        """Main brain processing function"""
        # Think about the input
        thought = self.think(user_input)
        
        # Get relevant memories
        analysis = self._analyze_input(user_input)
        relevant_memories = self._recall_relevant_memories(analysis["keywords"])
        
        # Get matching learning patterns
        matching_patterns = self._match_learning_patterns(analysis["intent"])
        
        # Generate intelligent response
        response_data = {
            "thought_process": asdict(thought),
            "analysis": analysis,
            "relevant_memories": [asdict(m) for m in relevant_memories],
            "learning_patterns": [asdict(l) for l in matching_patterns],
            "user_preferences": self.user_preferences,
            "brain_state": {
                "emotional_state": self.emotional_state,
                "attention_level": self.attention_level,
                "creativity_level": self.creativity_level
            }
        }
        
        return response_data

# Example usage and testing
if __name__ == "__main__":
    brain = HAPPYBrain()
    
    print("🧠 HAPPY Brain System Initialized")
    print("=" * 50)
    
    # Test brain processing
    test_input = "Hello HAPPY, can you help me create a Python calculator?"
    
    print(f"Input: {test_input}")
    print("\n🧠 Brain Processing:")
    
    result = brain.process_with_brain(test_input)
    
    print(f"Thought: {result['thought_process']['reasoning']}")
    print(f"Conclusion: {result['thought_process']['conclusion']}")
    print(f"Confidence: {result['thought_process']['confidence']:.2f}")
    print(f"Intent: {result['analysis']['intent']}")
    print(f"Emotion: {result['analysis']['emotion']}")
    print(f"Relevant Memories: {len(result['relevant_memories'])}")
    
    # Learn from interaction
    brain.learn_from_interaction(test_input, "I'll help you create a Python calculator!", True)
    
    print(f"\n📊 Brain Status:")
    status = brain.get_brain_status()
    print(f"Memories: {status['memories_count']}")
    print(f"Thoughts: {status['thoughts_count']}")
    print(f"Learning Patterns: {status['learnings_count']}")
