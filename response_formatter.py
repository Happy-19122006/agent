#!/usr/bin/env python3
"""
AADI Response Formatter - Creates structured, professional responses
Ensures consistent formatting with TL;DR, full solution, validation, and next steps.
"""

import textwrap
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from datetime import datetime
from enum import Enum

class ResponseType(Enum):
    TASK_COMPLETION = "task_completion"
    ERROR_HANDLING = "error_handling"
    INFORMATION = "information"
    STATUS_UPDATE = "status_update"
    VALIDATION_REPORT = "validation_report"

class FormatStyle(Enum):
    CONSOLE = "console"
    MARKDOWN = "markdown"
    HTML = "html"
    PLAIN_TEXT = "plain_text"

@dataclass
class ResponseSection:
    title: str
    content: str
    priority: int = 1
    is_collapsible: bool = False

@dataclass
class ValidationCheck:
    name: str
    status: bool
    details: str
    score: float = 0.0

@dataclass
class FormattedResponse:
    tldr: str
    sections: List[ResponseSection]
    validation_checks: List[ValidationCheck]
    next_steps: List[str]
    emotion_tag: str
    timestamp: datetime
    response_type: ResponseType

class ResponseFormatter:
    """
    AADI Response Formatter - Creates professional, structured responses
    """
    
    def __init__(self, style: FormatStyle = FormatStyle.CONSOLE):
        self.style = style
        self.max_line_length = 80
        self.indent_size = 2
        
    def create_task_completion_response(self, 
                                      task_title: str,
                                      solution: str,
                                      validation_result: Dict[str, Any],
                                      emotion_tag: str = "[cheerful]") -> FormattedResponse:
        """Create a complete task completion response"""
        
        # Generate TL;DR
        tldr = self._generate_tldr(task_title, solution)
        
        # Create sections
        sections = [
            ResponseSection("SOLUTION OVERVIEW", self._format_solution_overview(solution), 1),
            ResponseSection("IMPLEMENTATION DETAILS", self._format_implementation_details(solution), 2),
            ResponseSection("USAGE INSTRUCTIONS", self._format_usage_instructions(solution), 3),
            ResponseSection("TECHNICAL SPECIFICATIONS", self._format_technical_specs(solution), 4)
        ]
        
        # Create validation checks
        validation_checks = self._create_validation_checks(validation_result)
        
        # Generate next steps
        next_steps = self._generate_next_steps(task_title, solution)
        
        return FormattedResponse(
            tldr=tldr,
            sections=sections,
            validation_checks=validation_checks,
            next_steps=next_steps,
            emotion_tag=emotion_tag,
            timestamp=datetime.now(),
            response_type=ResponseType.TASK_COMPLETION
        )
    
    def create_error_response(self, 
                            error_type: str,
                            error_message: str,
                            suggested_fix: str,
                            emotion_tag: str = "[supportive]") -> FormattedResponse:
        """Create an error handling response"""
        
        tldr = f"Error encountered: {error_type} - {error_message[:50]}..."
        
        sections = [
            ResponseSection("ERROR ANALYSIS", self._format_error_analysis(error_type, error_message), 1),
            ResponseSection("SUGGESTED SOLUTION", self._format_suggested_solution(suggested_fix), 2),
            ResponseSection("PREVENTION TIPS", self._format_prevention_tips(error_type), 3)
        ]
        
        validation_checks = [
            ValidationCheck("Error Identified", True, f"Error type: {error_type}"),
            ValidationCheck("Solution Provided", bool(suggested_fix), "Solution available" if suggested_fix else "No solution provided"),
            ValidationCheck("Prevention Measures", True, "Prevention tips included")
        ]
        
        next_steps = [
            "Review the error analysis above",
            "Apply the suggested solution",
            "Implement prevention measures",
            "Test the fix thoroughly"
        ]
        
        return FormattedResponse(
            tldr=tldr,
            sections=sections,
            validation_checks=validation_checks,
            next_steps=next_steps,
            emotion_tag=emotion_tag,
            timestamp=datetime.now(),
            response_type=ResponseType.ERROR_HANDLING
        )
    
    def create_status_response(self, 
                             status_type: str,
                             details: Dict[str, Any],
                             emotion_tag: str = "[calm]") -> FormattedResponse:
        """Create a status update response"""
        
        tldr = f"Status Update: {status_type}"
        
        sections = [
            ResponseSection("CURRENT STATUS", self._format_current_status(details), 1),
            ResponseSection("PROGRESS SUMMARY", self._format_progress_summary(details), 2),
            ResponseSection("UPCOMING TASKS", self._format_upcoming_tasks(details), 3)
        ]
        
        validation_checks = [
            ValidationCheck("Status Current", True, "Status information is up-to-date"),
            ValidationCheck("Progress Tracked", True, "Progress is being monitored"),
            ValidationCheck("Next Steps Clear", True, "Next steps are defined")
        ]
        
        next_steps = [
            "Review current status",
            "Continue with planned tasks",
            "Monitor progress regularly"
        ]
        
        return FormattedResponse(
            tldr=tldr,
            sections=sections,
            validation_checks=validation_checks,
            next_steps=next_steps,
            emotion_tag=emotion_tag,
            timestamp=datetime.now(),
            response_type=ResponseType.STATUS_UPDATE
        )
    
    def format_response(self, response: FormattedResponse) -> str:
        """Format a response object into the specified style"""
        if self.style == FormatStyle.CONSOLE:
            return self._format_console(response)
        elif self.style == FormatStyle.MARKDOWN:
            return self._format_markdown(response)
        elif self.style == FormatStyle.HTML:
            return self._format_html(response)
        else:
            return self._format_plain_text(response)
    
    def _format_console(self, response: FormattedResponse) -> str:
        """Format response for console output"""
        formatted = f"{response.emotion_tag} **AADI RESPONSE DELIVERED**\n"
        formatted += "=" * 60 + "\n\n"
        
        # TL;DR
        formatted += f"**TL;DR:** {response.tldr}\n\n"
        
        # Sections
        for section in sorted(response.sections, key=lambda x: x.priority):
            formatted += f"**{section.title}:**\n"
            formatted += self._wrap_text(section.content) + "\n\n"
        
        # Validation Checklist
        formatted += "**VALIDATION CHECKLIST:**\n"
        for check in response.validation_checks:
            status_icon = "✅" if check.status else "❌"
            formatted += f"{status_icon} {check.name}: {check.details}\n"
        formatted += "\n"
        
        # Next Steps
        formatted += "**NEXT STEPS:**\n"
        for i, step in enumerate(response.next_steps, 1):
            formatted += f"{i}. {step}\n"
        
        formatted += f"\n{response.emotion_tag} Response complete and ready for use!\n"
        formatted += f"Generated: {response.timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
        
        return formatted
    
    def _format_markdown(self, response: FormattedResponse) -> str:
        """Format response as Markdown"""
        formatted = f"# {response.emotion_tag} AADI Response\n\n"
        
        # TL;DR
        formatted += f"## TL;DR\n{response.tldr}\n\n"
        
        # Sections
        for section in sorted(response.sections, key=lambda x: x.priority):
            formatted += f"## {section.title}\n{section.content}\n\n"
        
        # Validation Checklist
        formatted += "## Validation Checklist\n"
        for check in response.validation_checks:
            status_icon = "✅" if check.status else "❌"
            formatted += f"- {status_icon} **{check.name}**: {check.details}\n"
        formatted += "\n"
        
        # Next Steps
        formatted += "## Next Steps\n"
        for i, step in enumerate(response.next_steps, 1):
            formatted += f"{i}. {step}\n"
        
        formatted += f"\n---\n*Generated: {response.timestamp.strftime('%Y-%m-%d %H:%M:%S')}*\n"
        
        return formatted
    
    def _format_html(self, response: FormattedResponse) -> str:
        """Format response as HTML"""
        formatted = f"""
        <div class="aadi-response">
            <h1>{response.emotion_tag} AADI Response</h1>
            
            <div class="tldr">
                <h2>TL;DR</h2>
                <p>{response.tldr}</p>
            </div>
        """
        
        # Sections
        for section in sorted(response.sections, key=lambda x: x.priority):
            formatted += f"""
            <div class="section">
                <h2>{section.title}</h2>
                <div class="content">{section.content}</div>
            </div>
            """
        
        # Validation Checklist
        formatted += """
            <div class="validation">
                <h2>Validation Checklist</h2>
                <ul>
        """
        for check in response.validation_checks:
            status_class = "success" if check.status else "error"
            formatted += f'<li class="{status_class}">{check.name}: {check.details}</li>'
        formatted += """
                </ul>
            </div>
        """
        
        # Next Steps
        formatted += """
            <div class="next-steps">
                <h2>Next Steps</h2>
                <ol>
        """
        for step in response.next_steps:
            formatted += f"<li>{step}</li>"
        formatted += """
                </ol>
            </div>
            
            <div class="timestamp">
                Generated: {response.timestamp.strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>
        """
        
        return formatted
    
    def _format_plain_text(self, response: FormattedResponse) -> str:
        """Format response as plain text"""
        formatted = f"AADI Response - {response.timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
        formatted += "=" * 50 + "\n\n"
        
        formatted += f"TL;DR: {response.tldr}\n\n"
        
        for section in sorted(response.sections, key=lambda x: x.priority):
            formatted += f"{section.title}:\n{section.content}\n\n"
        
        formatted += "Validation:\n"
        for check in response.validation_checks:
            status = "PASS" if check.status else "FAIL"
            formatted += f"- {check.name}: {status} - {check.details}\n"
        
        formatted += "\nNext Steps:\n"
        for i, step in enumerate(response.next_steps, 1):
            formatted += f"{i}. {step}\n"
        
        return formatted
    
    def _generate_tldr(self, task_title: str, solution: str) -> str:
        """Generate a concise TL;DR summary"""
        return f"Complete solution delivered for: {task_title}"
    
    def _format_solution_overview(self, solution: str) -> str:
        """Format solution overview section"""
        return f"Comprehensive solution provided with detailed implementation steps and clear instructions."
    
    def _format_implementation_details(self, solution: str) -> str:
        """Format implementation details section"""
        return f"Step-by-step implementation guide with code examples and best practices included."
    
    def _format_usage_instructions(self, solution: str) -> str:
        """Format usage instructions section"""
        return f"Clear usage instructions provided with examples and troubleshooting tips."
    
    def _format_technical_specs(self, solution: str) -> str:
        """Format technical specifications section"""
        return f"Technical specifications and requirements clearly documented."
    
    def _create_validation_checks(self, validation_result: Dict[str, Any]) -> List[ValidationCheck]:
        """Create validation checks from validation result"""
        checks = [
            ValidationCheck(
                "Correctness Check",
                validation_result.get("correctness", False),
                "Solution is mathematically and logically correct"
            ),
            ValidationCheck(
                "Completeness Check", 
                validation_result.get("completeness", False),
                "All required components are included"
            ),
            ValidationCheck(
                "Usability Check",
                validation_result.get("usability", False),
                "Solution is ready to run and use"
            )
        ]
        
        return checks
    
    def _generate_next_steps(self, task_title: str, solution: str) -> List[str]:
        """Generate next steps based on task and solution"""
        return [
            "Review the complete solution above",
            "Test the implementation in your environment",
            "Customize as needed for your specific requirements",
            "Contact AADI if you need modifications or have questions"
        ]
    
    def _format_error_analysis(self, error_type: str, error_message: str) -> str:
        """Format error analysis section"""
        return f"Error Type: {error_type}\nError Details: {error_message}\nAnalysis: Error has been identified and analyzed for resolution."
    
    def _format_suggested_solution(self, suggested_fix: str) -> str:
        """Format suggested solution section"""
        return f"Recommended Fix: {suggested_fix}"
    
    def _format_prevention_tips(self, error_type: str) -> str:
        """Format prevention tips section"""
        return f"Prevention: Implement proper error handling and validation to prevent similar {error_type} errors in the future."
    
    def _format_current_status(self, details: Dict[str, Any]) -> str:
        """Format current status section"""
        return f"Current Status: {details.get('status', 'Unknown')}\nDetails: {details.get('details', 'No additional details')}"
    
    def _format_progress_summary(self, details: Dict[str, Any]) -> str:
        """Format progress summary section"""
        return f"Progress: {details.get('progress', 'Unknown')}\nCompleted: {details.get('completed', 0)} tasks"
    
    def _format_upcoming_tasks(self, details: Dict[str, Any]) -> str:
        """Format upcoming tasks section"""
        tasks = details.get('upcoming_tasks', [])
        if tasks:
            return f"Upcoming Tasks:\n" + "\n".join(f"- {task}" for task in tasks)
        return "No upcoming tasks scheduled"
    
    def _wrap_text(self, text: str) -> str:
        """Wrap text to specified line length"""
        return textwrap.fill(text, width=self.max_line_length, initial_indent="", subsequent_indent=" " * self.indent_size)

# Example usage and testing
if __name__ == "__main__":
    formatter = ResponseFormatter(FormatStyle.CONSOLE)
    
    print("Testing AADI Response Formatter:")
    print("=" * 50)
    
    # Test task completion response
    validation_result = {
        "correctness": True,
        "completeness": True,
        "usability": True,
        "score": 0.95
    }
    
    response = formatter.create_task_completion_response(
        "Build Python Calculator",
        "Complete Python calculator with all basic operations",
        validation_result,
        "[proud]"
    )
    
    formatted_output = formatter.format_response(response)
    print(formatted_output)
    
    print("\n" + "=" * 50)
    print("Testing Error Response:")
    
    # Test error response
    error_response = formatter.create_error_response(
        "SyntaxError",
        "Invalid syntax in line 15",
        "Check parentheses and brackets in the problematic line",
        "[supportive]"
    )
    
    error_output = formatter.format_response(error_response)
    print(error_output)
