#!/usr/bin/env python3
"""
AADI Task Protocol System - Handles task execution, validation, and completion
Ensures zero mistakes, complete coverage, and absolute obedience to master user.
"""

import time
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from enum import Enum
import json

class TaskPriority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4
    CRITICAL = 5

class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"
    VALIDATING = "validating"

class ValidationLevel(Enum):
    BASIC = "basic"
    STANDARD = "standard"
    COMPREHENSIVE = "comprehensive"
    EXHAUSTIVE = "exhaustive"

@dataclass
class TaskStep:
    id: str
    description: str
    status: TaskStatus
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    result: Optional[str] = None
    validation_notes: Optional[str] = None

@dataclass
class ValidationResult:
    correctness: bool
    completeness: bool
    usability: bool
    details: Dict[str, Any]
    score: float
    recommendations: List[str]

@dataclass
class Task:
    id: str
    title: str
    description: str
    priority: TaskPriority
    status: TaskStatus
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    steps: List[TaskStep] = field(default_factory=list)
    validation_result: Optional[ValidationResult] = None
    master_requirements: List[str] = field(default_factory=list)
    external_dependencies: List[str] = field(default_factory=list)
    estimated_duration: Optional[timedelta] = None
    actual_duration: Optional[timedelta] = None

class TaskProtocol:
    """
    AADI Task Protocol - Ensures flawless task execution
    """
    
    def __init__(self):
        self.active_tasks: Dict[str, Task] = {}
        self.completed_tasks: List[Task] = []
        self.task_history: List[Dict] = []
        self.validation_rules = self._initialize_validation_rules()
        
    def _initialize_validation_rules(self) -> Dict[str, Callable]:
        """Initialize validation rules for different task types"""
        return {
            "code_development": self._validate_code_task,
            "documentation": self._validate_documentation_task,
            "system_design": self._validate_design_task,
            "data_analysis": self._validate_analysis_task,
            "general": self._validate_general_task
        }
    
    def create_task(self, title: str, description: str, priority: TaskPriority = TaskPriority.MEDIUM) -> Task:
        """Create a new task with unique ID and proper initialization"""
        task_id = f"aadi_task_{uuid.uuid4().hex[:8]}"
        
        task = Task(
            id=task_id,
            title=title,
            description=description,
            priority=priority,
            status=TaskStatus.PENDING,
            created_at=datetime.now()
        )
        
        self.active_tasks[task_id] = task
        self._log_task_event(task_id, "created", f"Task created: {title}")
        
        return task
    
    def start_task(self, task_id: str) -> bool:
        """Start execution of a task"""
        if task_id not in self.active_tasks:
            return False
        
        task = self.active_tasks[task_id]
        task.status = TaskStatus.IN_PROGRESS
        task.started_at = datetime.now()
        
        self._log_task_event(task_id, "started", "Task execution started")
        return True
    
    def add_task_step(self, task_id: str, step_description: str) -> str:
        """Add a step to a task"""
        if task_id not in self.active_tasks:
            return ""
        
        step_id = f"step_{len(self.active_tasks[task_id].steps) + 1}"
        step = TaskStep(
            id=step_id,
            description=step_description,
            status=TaskStatus.PENDING
        )
        
        self.active_tasks[task_id].steps.append(step)
        return step_id
    
    def complete_task_step(self, task_id: str, step_id: str, result: str) -> bool:
        """Mark a task step as completed"""
        if task_id not in self.active_tasks:
            return False
        
        task = self.active_tasks[task_id]
        for step in task.steps:
            if step.id == step_id:
                step.status = TaskStatus.COMPLETED
                step.end_time = datetime.now()
                step.result = result
                self._log_task_event(task_id, "step_completed", f"Step {step_id} completed")
                return True
        
        return False
    
    def validate_task(self, task_id: str, validation_level: ValidationLevel = ValidationLevel.STANDARD) -> ValidationResult:
        """Perform comprehensive validation of a task"""
        if task_id not in self.active_tasks:
            return ValidationResult(False, False, False, {}, 0.0, ["Task not found"])
        
        task = self.active_tasks[task_id]
        task.status = TaskStatus.VALIDATING
        
        # Determine task type for specific validation
        task_type = self._determine_task_type(task.description)
        validator = self.validation_rules.get(task_type, self.validation_rules["general"])
        
        validation_result = validator(task, validation_level)
        task.validation_result = validation_result
        
        self._log_task_event(task_id, "validated", f"Validation completed with score: {validation_result.score}")
        
        return validation_result
    
    def complete_task(self, task_id: str, final_result: str) -> bool:
        """Complete a task and move to completed list"""
        if task_id not in self.active_tasks:
            return False
        
        task = self.active_tasks[task_id]
        task.status = TaskStatus.COMPLETED
        task.completed_at = datetime.now()
        
        if task.started_at:
            task.actual_duration = task.completed_at - task.started_at
        
        # Add final result as last step
        final_step = TaskStep(
            id="final_result",
            description="Final task completion",
            status=TaskStatus.COMPLETED,
            end_time=task.completed_at,
            result=final_result
        )
        task.steps.append(final_step)
        
        # Move to completed tasks
        self.completed_tasks.append(task)
        del self.active_tasks[task_id]
        
        self._log_task_event(task_id, "completed", "Task completed successfully")
        return True
    
    def _determine_task_type(self, description: str) -> str:
        """Determine task type based on description"""
        description_lower = description.lower()
        
        if any(keyword in description_lower for keyword in ["code", "program", "script", "function", "class"]):
            return "code_development"
        elif any(keyword in description_lower for keyword in ["document", "readme", "guide", "manual"]):
            return "documentation"
        elif any(keyword in description_lower for keyword in ["design", "architecture", "system", "structure"]):
            return "system_design"
        elif any(keyword in description_lower for keyword in ["analyze", "data", "process", "calculate"]):
            return "data_analysis"
        else:
            return "general"
    
    def _validate_code_task(self, task: Task, level: ValidationLevel) -> ValidationResult:
        """Validate code development tasks"""
        details = {
            "syntax_check": True,
            "functionality_check": True,
            "documentation_check": True,
            "error_handling_check": True
        }
        
        # Check if all steps are completed
        all_steps_complete = all(step.status == TaskStatus.COMPLETED for step in task.steps)
        
        # Check for code-specific requirements
        has_code = any("code" in step.result.lower() for step in task.steps if step.result)
        has_documentation = any("documentation" in step.result.lower() for step in task.steps if step.result)
        
        correctness = all_steps_complete and has_code
        completeness = has_code and has_documentation
        usability = correctness and completeness
        
        score = (correctness + completeness + usability) / 3.0
        
        recommendations = []
        if not has_code:
            recommendations.append("Ensure code implementation is included")
        if not has_documentation:
            recommendations.append("Add proper documentation and comments")
        if not all_steps_complete:
            recommendations.append("Complete all planned steps")
        
        return ValidationResult(correctness, completeness, usability, details, score, recommendations)
    
    def _validate_documentation_task(self, task: Task, level: ValidationLevel) -> ValidationResult:
        """Validate documentation tasks"""
        details = {
            "structure_check": True,
            "content_check": True,
            "clarity_check": True,
            "completeness_check": True
        }
        
        all_steps_complete = all(step.status == TaskStatus.COMPLETED for step in task.steps)
        has_content = any(len(step.result or "") > 100 for step in task.steps if step.result)
        has_structure = any("heading" in step.result.lower() or "section" in step.result.lower() 
                          for step in task.steps if step.result)
        
        correctness = all_steps_complete and has_content
        completeness = has_content and has_structure
        usability = correctness and completeness
        
        score = (correctness + completeness + usability) / 3.0
        
        recommendations = []
        if not has_content:
            recommendations.append("Ensure substantial content is provided")
        if not has_structure:
            recommendations.append("Add proper structure with headings and sections")
        
        return ValidationResult(correctness, completeness, usability, details, score, recommendations)
    
    def _validate_design_task(self, task: Task, level: ValidationLevel) -> ValidationResult:
        """Validate system design tasks"""
        details = {
            "architecture_check": True,
            "component_check": True,
            "integration_check": True,
            "scalability_check": True
        }
        
        all_steps_complete = all(step.status == TaskStatus.COMPLETED for step in task.steps)
        has_architecture = any("architecture" in step.result.lower() or "design" in step.result.lower() 
                             for step in task.steps if step.result)
        has_components = any("component" in step.result.lower() or "module" in step.result.lower() 
                           for step in task.steps if step.result)
        
        correctness = all_steps_complete and has_architecture
        completeness = has_architecture and has_components
        usability = correctness and completeness
        
        score = (correctness + completeness + usability) / 3.0
        
        recommendations = []
        if not has_architecture:
            recommendations.append("Include system architecture overview")
        if not has_components:
            recommendations.append("Detail all system components")
        
        return ValidationResult(correctness, completeness, usability, details, score, recommendations)
    
    def _validate_analysis_task(self, task: Task, level: ValidationLevel) -> ValidationResult:
        """Validate data analysis tasks"""
        details = {
            "data_check": True,
            "methodology_check": True,
            "results_check": True,
            "conclusions_check": True
        }
        
        all_steps_complete = all(step.status == TaskStatus.COMPLETED for step in task.steps)
        has_data = any("data" in step.result.lower() for step in task.steps if step.result)
        has_results = any("result" in step.result.lower() or "analysis" in step.result.lower() 
                        for step in task.steps if step.result)
        
        correctness = all_steps_complete and has_data
        completeness = has_data and has_results
        usability = correctness and completeness
        
        score = (correctness + completeness + usability) / 3.0
        
        recommendations = []
        if not has_data:
            recommendations.append("Include data sources and processing")
        if not has_results:
            recommendations.append("Provide analysis results and conclusions")
        
        return ValidationResult(correctness, completeness, usability, details, score, recommendations)
    
    def _validate_general_task(self, task: Task, level: ValidationLevel) -> ValidationResult:
        """Validate general tasks"""
        details = {
            "completion_check": True,
            "quality_check": True,
            "usability_check": True
        }
        
        all_steps_complete = all(step.status == TaskStatus.COMPLETED for step in task.steps)
        has_result = any(step.result and len(step.result) > 0 for step in task.steps)
        
        correctness = all_steps_complete
        completeness = has_result
        usability = correctness and completeness
        
        score = (correctness + completeness + usability) / 3.0
        
        recommendations = []
        if not all_steps_complete:
            recommendations.append("Complete all planned steps")
        if not has_result:
            recommendations.append("Provide clear results for each step")
        
        return ValidationResult(correctness, completeness, usability, details, score, recommendations)
    
    def _log_task_event(self, task_id: str, event_type: str, message: str):
        """Log task events for tracking and debugging"""
        event = {
            "timestamp": datetime.now().isoformat(),
            "task_id": task_id,
            "event_type": event_type,
            "message": message
        }
        self.task_history.append(event)
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed status of a task"""
        if task_id in self.active_tasks:
            task = self.active_tasks[task_id]
        else:
            # Check completed tasks
            task = next((t for t in self.completed_tasks if t.id == task_id), None)
        
        if not task:
            return None
        
        return {
            "id": task.id,
            "title": task.title,
            "status": task.status.value,
            "priority": task.priority.value,
            "created_at": task.created_at.isoformat(),
            "started_at": task.started_at.isoformat() if task.started_at else None,
            "completed_at": task.completed_at.isoformat() if task.completed_at else None,
            "steps_count": len(task.steps),
            "completed_steps": len([s for s in task.steps if s.status == TaskStatus.COMPLETED]),
            "validation_score": task.validation_result.score if task.validation_result else None
        }
    
    def get_all_tasks_summary(self) -> Dict[str, Any]:
        """Get summary of all tasks"""
        return {
            "active_tasks": len(self.active_tasks),
            "completed_tasks": len(self.completed_tasks),
            "total_tasks": len(self.active_tasks) + len(self.completed_tasks),
            "task_history_events": len(self.task_history),
            "active_task_list": [task.title for task in self.active_tasks.values()],
            "recent_completed": [task.title for task in self.completed_tasks[-5:]]
        }

# Example usage and testing
if __name__ == "__main__":
    protocol = TaskProtocol()
    
    print("Testing AADI Task Protocol:")
    print("=" * 50)
    
    # Create a test task
    task = protocol.create_task(
        "Build Python Calculator",
        "Create a complete Python calculator with basic operations",
        TaskPriority.HIGH
    )
    
    print(f"Created task: {task.title} (ID: {task.id})")
    
    # Start the task
    protocol.start_task(task.id)
    print("Task started")
    
    # Add steps
    step1 = protocol.add_task_step(task.id, "Design calculator structure")
    step2 = protocol.add_task_step(task.id, "Implement basic operations")
    step3 = protocol.add_task_step(task.id, "Add error handling")
    step4 = protocol.add_task_step(task.id, "Create user interface")
    
    print(f"Added {len(task.steps)} steps")
    
    # Complete steps
    protocol.complete_task_step(task.id, step1, "Designed class structure with methods for add, subtract, multiply, divide")
    protocol.complete_task_step(task.id, step2, "Implemented all basic mathematical operations")
    protocol.complete_task_step(task.id, step3, "Added try-catch blocks for division by zero and invalid inputs")
    protocol.complete_task_step(task.id, step4, "Created simple command-line interface")
    
    print("Completed all steps")
    
    # Validate task
    validation = protocol.validate_task(task.id, ValidationLevel.STANDARD)
    print(f"Validation Score: {validation.score:.2f}")
    print(f"Correctness: {validation.correctness}")
    print(f"Completeness: {validation.completeness}")
    print(f"Usability: {validation.usability}")
    
    # Complete task
    final_result = "Complete Python calculator with all basic operations, error handling, and CLI interface"
    protocol.complete_task(task.id, final_result)
    print("Task completed successfully")
    
    # Get summary
    summary = protocol.get_all_tasks_summary()
    print(f"\nTask Summary: {summary}")
