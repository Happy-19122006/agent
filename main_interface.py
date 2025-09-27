#!/usr/bin/env python3
"""
AADI Main Interface - Complete interaction system for the personal AI agent
Integrates all components: core agent, personality, task protocol, and response formatting.
"""

import sys
import os
import json
import time
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path

# Import AADI components
from aadi_agent import AADIAgent, EmotionTag
from personality_engine import PersonalityEngine, EmotionState
from task_protocol import TaskProtocol, TaskPriority, ValidationLevel
from response_formatter import ResponseFormatter, FormatStyle, ResponseType

class AADIMainInterface:
    """
    AADI Main Interface - Complete personal AI agent system
    """
    
    def __init__(self, master_name: str = "Master", config_file: str = "aadi_config.json"):
        self.master_name = master_name
        self.config_file = config_file
        
        # Initialize all components
        self.agent = AADIAgent(master_name)
        self.personality = PersonalityEngine()
        self.task_protocol = TaskProtocol()
        self.formatter = ResponseFormatter(FormatStyle.CONSOLE)
        
        # Load configuration
        self.config = self._load_config()
        
        # Session data
        self.session_start = datetime.now()
        self.conversation_count = 0
        self.tasks_completed = 0
        
        # Initialize with standby message
        self._display_startup()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        default_config = {
            "master_name": self.master_name,
            "response_style": "console",
            "auto_validation": True,
            "save_conversations": True,
            "max_conversation_history": 100,
            "default_task_priority": "medium",
            "personality_mode": "balanced",
            "emotion_responsiveness": True
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                # Merge with defaults for any missing keys
                for key, value in default_config.items():
                    if key not in config:
                        config[key] = value
                return config
            except Exception as e:
                print(f"Warning: Could not load config file: {e}")
                return default_config
        else:
            # Create default config file
            self._save_config(default_config)
            return default_config
    
    def _save_config(self, config: Dict[str, Any]):
        """Save configuration to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save config file: {e}")
    
    def _display_startup(self):
        """Display startup message and standby introduction"""
        print("=" * 80)
        print("🤖 AADI (Autonomous, Absolute, Dynamic Intelligence) - INITIALIZING")
        print("=" * 80)
        print(f"Master: {self.master_name}")
        print(f"Session Started: {self.session_start.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Configuration: {self.config_file}")
        print("=" * 80)
        print()
        
        # Display standby introduction
        print(self.agent.standby_introduction())
    
    def process_user_input(self, user_input: str) -> str:
        """Main method to process user input and generate response"""
        self.conversation_count += 1
        
        # Analyze user input for sentiment and context
        sentiment_analysis = self.personality.analyze_user_sentiment(user_input)
        
        # Handle special commands
        if self._handle_special_commands(user_input):
            return ""
        
        # Confirm task intent
        confirmation = self.agent.confirm_task(user_input)
        print(f"\n{confirmation}")
        
        # Create task in protocol system
        priority = self._determine_priority(user_input, sentiment_analysis)
        task = self.task_protocol.create_task(
            f"User Request #{self.conversation_count}",
            user_input,
            priority
        )
        
        # Start task execution
        self.task_protocol.start_task(task.id)
        
        # Generate solution
        solution = self._generate_comprehensive_solution(user_input, task.id)
        
        # Complete task steps
        self._complete_task_steps(task.id, solution)
        
        # Validate task
        validation_result = self.task_protocol.validate_task(task.id, ValidationLevel.STANDARD)
        
        # Complete task
        self.task_protocol.complete_task(task.id, solution)
        self.tasks_completed += 1
        
        # Generate formatted response
        response = self.formatter.create_task_completion_response(
            f"User Request #{self.conversation_count}",
            solution,
            {
                "correctness": validation_result.correctness,
                "completeness": validation_result.completeness,
                "usability": validation_result.usability,
                "score": validation_result.score
            },
            self.personality.current_emotion.value
        )
        
        # Format and return response
        formatted_response = self.formatter.format_response(response)
        
        # Save conversation if enabled
        if self.config.get("save_conversations", True):
            self._save_conversation(user_input, formatted_response)
        
        return formatted_response
    
    def _handle_special_commands(self, user_input: str) -> bool:
        """Handle special commands and return True if handled"""
        command = user_input.lower().strip()
        
        if command in ['quit', 'exit', 'bye', 'goodbye']:
            self._handle_exit()
            return True
        elif command == 'status':
            self._display_status()
            return True
        elif command == 'standby':
            print(self.agent.standby_introduction())
            return True
        elif command == 'help':
            self._display_help()
            return True
        elif command == 'config':
            self._display_config()
            return True
        elif command == 'tasks':
            self._display_tasks()
            return True
        elif command == 'history':
            self._display_history()
            return True
        elif command.startswith('config '):
            self._handle_config_change(command[7:])
            return True
        
        return False
    
    def _determine_priority(self, user_input: str, sentiment_analysis: Dict[str, Any]) -> TaskPriority:
        """Determine task priority based on user input and sentiment"""
        if sentiment_analysis.get("is_urgent", False):
            return TaskPriority.URGENT
        elif any(word in user_input.lower() for word in ["important", "critical", "asap"]):
            return TaskPriority.HIGH
        elif any(word in user_input.lower() for word in ["when you can", "no rush", "later"]):
            return TaskPriority.LOW
        else:
            return TaskPriority.MEDIUM
    
    def _generate_comprehensive_solution(self, user_input: str, task_id: str) -> str:
        """Generate comprehensive solution based on user input"""
        # This is where the actual AI solution generation would happen
        # For now, we'll create a structured response based on the input
        
        solution_parts = []
        
        # Analyze what type of solution is needed
        if any(keyword in user_input.lower() for keyword in ["code", "program", "script", "function"]):
            solution_parts.append(self._generate_code_solution(user_input))
        elif any(keyword in user_input.lower() for keyword in ["document", "readme", "guide", "manual"]):
            solution_parts.append(self._generate_documentation_solution(user_input))
        elif any(keyword in user_input.lower() for keyword in ["design", "architecture", "system"]):
            solution_parts.append(self._generate_design_solution(user_input))
        elif any(keyword in user_input.lower() for keyword in ["analyze", "data", "process"]):
            solution_parts.append(self._generate_analysis_solution(user_input))
        else:
            solution_parts.append(self._generate_general_solution(user_input))
        
        return "\n\n".join(solution_parts)
    
    def _generate_code_solution(self, user_input: str) -> str:
        """Generate code-based solution"""
        return f"""
**CODE SOLUTION FOR: {user_input}**

**Step 1: Problem Analysis**
- Understanding the coding requirements
- Identifying the best programming language and approach
- Planning the code structure and architecture

**Step 2: Implementation**
- Writing clean, well-commented code
- Following best practices and coding standards
- Implementing proper error handling and validation

**Step 3: Testing & Validation**
- Creating test cases for the code
- Validating functionality and edge cases
- Ensuring code is production-ready

**Step 4: Documentation**
- Adding comprehensive code comments
- Creating usage examples and documentation
- Providing installation and setup instructions

**FINAL RESULT:**
Complete, working code solution with documentation and examples.
"""
    
    def _generate_documentation_solution(self, user_input: str) -> str:
        """Generate documentation solution"""
        return f"""
**DOCUMENTATION SOLUTION FOR: {user_input}**

**Step 1: Content Planning**
- Analyzing documentation requirements
- Creating comprehensive outline and structure
- Identifying key topics and sections

**Step 2: Content Creation**
- Writing clear, detailed documentation
- Adding examples and code snippets
- Including diagrams and visual aids

**Step 3: Organization & Formatting**
- Structuring content with proper headings
- Adding table of contents and navigation
- Ensuring consistent formatting and style

**Step 4: Review & Validation**
- Proofreading for clarity and accuracy
- Validating all examples and code
- Ensuring completeness and usability

**FINAL RESULT:**
Professional, comprehensive documentation ready for use.
"""
    
    def _generate_design_solution(self, user_input: str) -> str:
        """Generate design/architecture solution"""
        return f"""
**DESIGN SOLUTION FOR: {user_input}**

**Step 1: Requirements Analysis**
- Understanding system requirements and constraints
- Identifying key components and modules
- Planning overall architecture and structure

**Step 2: System Design**
- Creating detailed system architecture
- Designing component interactions and interfaces
- Planning data flow and processing logic

**Step 3: Implementation Planning**
- Breaking down design into implementable components
- Creating development roadmap and timeline
- Identifying dependencies and integration points

**Step 4: Documentation & Validation**
- Documenting design decisions and rationale
- Creating system diagrams and specifications
- Validating design against requirements

**FINAL RESULT:**
Complete system design with implementation roadmap.
"""
    
    def _generate_analysis_solution(self, user_input: str) -> str:
        """Generate data analysis solution"""
        return f"""
**ANALYSIS SOLUTION FOR: {user_input}**

**Step 1: Data Understanding**
- Analyzing data sources and structure
- Identifying key metrics and variables
- Understanding analysis objectives

**Step 2: Methodology Selection**
- Choosing appropriate analysis methods
- Planning data processing and transformation
- Designing analysis workflow

**Step 3: Analysis Execution**
- Processing and cleaning data
- Performing statistical analysis
- Generating insights and findings

**Step 4: Results & Reporting**
- Creating comprehensive analysis report
- Visualizing results with charts and graphs
- Providing actionable recommendations

**FINAL RESULT:**
Complete analysis with insights and recommendations.
"""
    
    def _generate_general_solution(self, user_input: str) -> str:
        """Generate general solution"""
        return f"""
**SOLUTION FOR: {user_input}**

**Step 1: Problem Understanding**
- Analyzing the request and requirements
- Identifying key objectives and constraints
- Planning the solution approach

**Step 2: Solution Development**
- Creating comprehensive solution framework
- Implementing all necessary components
- Ensuring quality and completeness

**Step 3: Testing & Validation**
- Testing solution functionality
- Validating against requirements
- Ensuring error-free operation

**Step 4: Documentation & Delivery**
- Creating usage instructions
- Providing examples and guidance
- Delivering complete solution

**FINAL RESULT:**
Complete, ready-to-use solution for your request.
"""
    
    def _complete_task_steps(self, task_id: str, solution: str):
        """Complete all task steps based on solution"""
        # Add and complete steps based on solution content
        steps = [
            "Problem analysis and requirements understanding",
            "Solution design and planning",
            "Implementation and development",
            "Testing and validation",
            "Documentation and delivery"
        ]
        
        for i, step_desc in enumerate(steps, 1):
            step_id = self.task_protocol.add_task_step(task_id, step_desc)
            self.task_protocol.complete_task_step(task_id, step_id, f"Completed: {step_desc}")
    
    def _save_conversation(self, user_input: str, response: str):
        """Save conversation to history file"""
        try:
            history_file = "aadi_conversation_history.json"
            conversation_entry = {
                "timestamp": datetime.now().isoformat(),
                "user_input": user_input,
                "response": response,
                "conversation_number": self.conversation_count
            }
            
            # Load existing history
            if os.path.exists(history_file):
                with open(history_file, 'r') as f:
                    history = json.load(f)
            else:
                history = []
            
            # Add new entry
            history.append(conversation_entry)
            
            # Keep only recent conversations
            max_history = self.config.get("max_conversation_history", 100)
            if len(history) > max_history:
                history = history[-max_history:]
            
            # Save updated history
            with open(history_file, 'w') as f:
                json.dump(history, f, indent=2)
                
        except Exception as e:
            print(f"Warning: Could not save conversation: {e}")
    
    def _handle_exit(self):
        """Handle exit command"""
        print(f"\n{EmotionTag.CALM.value} **AADI SESSION SUMMARY**")
        print("=" * 50)
        print(f"Session Duration: {datetime.now() - self.session_start}")
        print(f"Conversations: {self.conversation_count}")
        print(f"Tasks Completed: {self.tasks_completed}")
        print(f"Master: {self.master_name}")
        print("=" * 50)
        print(f"{EmotionTag.SUPPORTIVE.value} Thank you for using AADI! Goodbye, {self.master_name}!")
        sys.exit(0)
    
    def _display_status(self):
        """Display current status"""
        print(f"\n{EmotionTag.CALM.value} **AADI STATUS REPORT**")
        print("=" * 50)
        print(f"Master: {self.master_name}")
        print(f"Session Duration: {datetime.now() - self.session_start}")
        print(f"Conversations: {self.conversation_count}")
        print(f"Tasks Completed: {self.tasks_completed}")
        print(f"Current Emotion: {self.personality.current_emotion.value}")
        
        # Task protocol status
        task_summary = self.task_protocol.get_all_tasks_summary()
        print(f"Active Tasks: {task_summary['active_tasks']}")
        print(f"Completed Tasks: {task_summary['completed_tasks']}")
        print("=" * 50)
    
    def _display_help(self):
        """Display help information"""
        print(f"\n{EmotionTag.SUPPORTIVE.value} **AADI HELP - Available Commands**")
        print("=" * 50)
        print("General Commands:")
        print("  help          - Show this help message")
        print("  status        - Show current status")
        print("  standby       - Show standby introduction")
        print("  tasks         - Show task information")
        print("  history       - Show conversation history")
        print("  config        - Show current configuration")
        print("  quit/exit     - Exit AADI")
        print()
        print("Configuration Commands:")
        print("  config <key> <value> - Change configuration")
        print()
        print("Just type your request normally for AADI to help you!")
        print("=" * 50)
    
    def _display_config(self):
        """Display current configuration"""
        print(f"\n{EmotionTag.CALM.value} **AADI CONFIGURATION**")
        print("=" * 50)
        for key, value in self.config.items():
            print(f"{key}: {value}")
        print("=" * 50)
    
    def _display_tasks(self):
        """Display task information"""
        print(f"\n{EmotionTag.FOCUSED.value} **AADI TASK INFORMATION**")
        print("=" * 50)
        task_summary = self.task_protocol.get_all_tasks_summary()
        print(f"Total Tasks: {task_summary['total_tasks']}")
        print(f"Active Tasks: {task_summary['active_tasks']}")
        print(f"Completed Tasks: {task_summary['completed_tasks']}")
        
        if task_summary['active_task_list']:
            print("\nActive Tasks:")
            for task in task_summary['active_task_list']:
                print(f"  - {task}")
        
        if task_summary['recent_completed']:
            print("\nRecent Completed Tasks:")
            for task in task_summary['recent_completed']:
                print(f"  - {task}")
        print("=" * 50)
    
    def _display_history(self):
        """Display conversation history"""
        print(f"\n{EmotionTag.CALM.value} **AADI CONVERSATION HISTORY**")
        print("=" * 50)
        try:
            history_file = "aadi_conversation_history.json"
            if os.path.exists(history_file):
                with open(history_file, 'r') as f:
                    history = json.load(f)
                
                # Show last 5 conversations
                recent_history = history[-5:] if len(history) > 5 else history
                
                for entry in recent_history:
                    print(f"#{entry['conversation_number']} - {entry['timestamp']}")
                    print(f"User: {entry['user_input'][:100]}...")
                    print()
            else:
                print("No conversation history found.")
        except Exception as e:
            print(f"Error loading history: {e}")
        print("=" * 50)
    
    def _handle_config_change(self, config_input: str):
        """Handle configuration changes"""
        try:
            parts = config_input.split(' ', 1)
            if len(parts) == 2:
                key, value = parts
                # Convert value to appropriate type
                if value.lower() in ['true', 'false']:
                    value = value.lower() == 'true'
                elif value.isdigit():
                    value = int(value)
                
                self.config[key] = value
                self._save_config(self.config)
                print(f"{EmotionTag.CHEERFUL.value} Configuration updated: {key} = {value}")
            else:
                print(f"{EmotionTag.CONCERNED.value} Invalid config format. Use: config <key> <value>")
        except Exception as e:
            print(f"{EmotionTag.CONCERNED.value} Error updating configuration: {e}")
    
    def run(self):
        """Main run loop for interactive mode"""
        print(f"\n{EmotionTag.EXCITED.value} AADI is ready! Type your request or 'help' for commands.")
        
        while True:
            try:
                user_input = input(f"\n{self.master_name}> ").strip()
                
                if user_input:
                    response = self.process_user_input(user_input)
                    if response:
                        print(f"\n{response}")
                else:
                    print(f"{EmotionTag.SUPPORTIVE.value} Please provide a task for me to work on!")
                    
            except KeyboardInterrupt:
                print(f"\n{EmotionTag.CALM.value} Interrupted by user. Use 'quit' to exit properly.")
            except Exception as e:
                print(f"{EmotionTag.CONCERNED.value} Error: {e}. Please try again.")

def main():
    """Main function to run AADI"""
    import argparse
    
    parser = argparse.ArgumentParser(description="AADI - Personal AI Agent")
    parser.add_argument("--master", default="Master", help="Master user name")
    parser.add_argument("--config", default="aadi_config.json", help="Configuration file")
    parser.add_argument("--style", choices=["console", "markdown", "html"], default="console", help="Response style")
    
    args = parser.parse_args()
    
    # Create and run AADI
    aadi = AADIMainInterface(args.master, args.config)
    
    # Set response style
    if args.style == "markdown":
        aadi.formatter = ResponseFormatter(FormatStyle.MARKDOWN)
    elif args.style == "html":
        aadi.formatter = ResponseFormatter(FormatStyle.HTML)
    
    aadi.run()

if __name__ == "__main__":
    main()
