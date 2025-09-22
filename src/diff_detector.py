"""
Difference Detection Module

This module provides functionality to compare text content between different
versions of PDF documents and identify changes.
"""

import difflib
from typing import List, Dict, Tuple, Any
import re
from dataclasses import dataclass
from enum import Enum


class ChangeType(Enum):
    """Enumeration for different types of changes."""
    ADDITION = "ADDITION"
    DELETION = "DELETION"
    MODIFICATION = "MODIFICATION"
    NO_CHANGE = "NO_CHANGE"


@dataclass
class Change:
    """Data class to represent a change between document versions."""
    change_type: ChangeType
    line_number: int
    old_content: str
    new_content: str
    context_before: str = ""
    context_after: str = ""
    confidence: float = 1.0
    change_description: str = ""
    section_context: str = ""
    change_category: str = ""
    
    def __str__(self):
        return f"{self.change_type.value} at line {self.line_number}: '{self.old_content}' -> '{self.new_content}'"
    
    def get_detailed_description(self) -> str:
        """Generate a detailed description of the change."""
        if self.change_description:
            return self.change_description
            
        if self.change_type == ChangeType.ADDITION:
            return f"Added new content: '{self.new_content[:100]}...'"
        elif self.change_type == ChangeType.DELETION:
            return f"Removed content: '{self.old_content[:100]}...'"
        elif self.change_type == ChangeType.MODIFICATION:
            return f"Modified content from '{self.old_content[:50]}...' to '{self.new_content[:50]}...'"
        else:
            return "No change detected"


class DocumentComparator:
    """Class to handle document comparison and change detection."""
    
    def __init__(self, context_lines: int = 3):
        """
        Initialize the comparator.
        
        Args:
            context_lines (int): Number of context lines to include around changes
        """
        self.context_lines = context_lines
    
    def compare_documents(self, old_text: str, new_text: str, 
                         old_version: str = "Previous", 
                         new_version: str = "Current") -> List[Change]:
        """
        Compare two document texts and identify changes.
        
        Args:
            old_text (str): Text content of the older document
            new_text (str): Text content of the newer document
            old_version (str): Version identifier for old document
            new_version (str): Version identifier for new document
            
        Returns:
            List[Change]: List of identified changes
        """
        old_lines = old_text.splitlines()
        new_lines = new_text.splitlines()
        
        changes = []
        differ = difflib.unified_diff(
            old_lines, new_lines,
            fromfile=old_version,
            tofile=new_version,
            lineterm='',
            n=self.context_lines
        )
        
        diff_lines = list(differ)
        changes = self._parse_unified_diff(diff_lines, old_lines, new_lines)
        
        return changes
    
    def _parse_unified_diff(self, diff_lines: List[str], 
                           old_lines: List[str], 
                           new_lines: List[str]) -> List[Change]:
        """
        Parse unified diff output into Change objects.
        
        Args:
            diff_lines (List[str]): Output from unified_diff
            old_lines (List[str]): Original document lines
            new_lines (List[str]): New document lines
            
        Returns:
            List[Change]: Parsed changes
        """
        changes = []
        current_old_line = 0
        current_new_line = 0
        
        i = 0
        while i < len(diff_lines):
            line = diff_lines[i]
            
            # Parse hunk header
            if line.startswith('@@'):
                hunk_match = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', line)
                if hunk_match:
                    current_old_line = int(hunk_match.group(1)) - 1
                    current_new_line = int(hunk_match.group(3)) - 1
                i += 1
                continue
            
            # Skip file headers
            if line.startswith('---') or line.startswith('+++'):
                i += 1
                continue
            
            # Process change lines
            if line.startswith('-'):
                # Deletion
                old_content = line[1:]
                context_before, context_after = self._get_context(
                    old_lines, current_old_line, self.context_lines
                )
                
                changes.append(Change(
                    change_type=ChangeType.DELETION,
                    line_number=current_old_line + 1,
                    old_content=old_content,
                    new_content="",
                    context_before=context_before,
                    context_after=context_after
                ))
                current_old_line += 1
                
            elif line.startswith('+'):
                # Addition
                new_content = line[1:]
                context_before, context_after = self._get_context(
                    new_lines, current_new_line, self.context_lines
                )
                
                changes.append(Change(
                    change_type=ChangeType.ADDITION,
                    line_number=current_new_line + 1,
                    old_content="",
                    new_content=new_content,
                    context_before=context_before,
                    context_after=context_after
                ))
                current_new_line += 1
                
            elif line.startswith(' '):
                # Context line (no change)
                current_old_line += 1
                current_new_line += 1
            
            i += 1
        
        return self._merge_modifications(changes)
    
    def _get_context(self, lines: List[str], line_num: int, context_size: int) -> Tuple[str, str]:
        """
        Get context lines before and after a specific line.
        
        Args:
            lines (List[str]): All lines in the document
            line_num (int): Target line number
            context_size (int): Number of context lines
            
        Returns:
            Tuple[str, str]: Context before and after
        """
        start = max(0, line_num - context_size)
        end = min(len(lines), line_num + context_size + 1)
        
        context_before = '\n'.join(lines[start:line_num])
        context_after = '\n'.join(lines[line_num + 1:end])
        
        return context_before, context_after
    
    def _merge_modifications(self, changes: List[Change]) -> List[Change]:
        """
        Merge adjacent deletions and additions into modifications.
        
        Args:
            changes (List[Change]): List of changes to process
            
        Returns:
            List[Change]: Processed changes with modifications merged
        """
        if not changes:
            return changes
        
        merged_changes = []
        i = 0
        
        while i < len(changes):
            current = changes[i]
            
            # Check if current deletion is followed by addition (modification)
            if (current.change_type == ChangeType.DELETION and 
                i + 1 < len(changes) and 
                changes[i + 1].change_type == ChangeType.ADDITION):
                
                next_change = changes[i + 1]
                merged_change = Change(
                    change_type=ChangeType.MODIFICATION,
                    line_number=current.line_number,
                    old_content=current.old_content,
                    new_content=next_change.new_content,
                    context_before=current.context_before,
                    context_after=current.context_after
                )
                # Analyze and categorize the change
                merged_change = self._analyze_change_details(merged_change)
                merged_changes.append(merged_change)
                i += 2  # Skip both deletion and addition
            else:
                # Analyze single changes too
                analyzed_change = self._analyze_change_details(current)
                merged_changes.append(analyzed_change)
                i += 1
        
        return merged_changes
    
    def _analyze_change_details(self, change: Change) -> Change:
        """
        Analyze a change to provide detailed descriptions and categorization.
        
        Args:
            change (Change): The change to analyze
            
        Returns:
            Change: Change with enhanced details
        """
        # Determine change category based on content
        old_lower = change.old_content.lower()
        new_lower = change.new_content.lower()
        
        # Categorize changes
        if any(word in old_lower or word in new_lower for word in ['version', 'v.', 'revision']):
            change.change_category = "Version Information"
        elif any(word in old_lower or word in new_lower for word in ['date', 'time', 'month', 'year']):
            change.change_category = "Date/Time Information"
        elif any(word in old_lower or word in new_lower for word in ['page', 'section', 'chapter']):
            change.change_category = "Document Structure"
        elif any(word in old_lower or word in new_lower for word in ['protocol', 'procedure', 'method']):
            change.change_category = "Protocol/Methodology"
        elif any(word in old_lower or word in new_lower for word in ['result', 'outcome', 'finding']):
            change.change_category = "Results/Findings"
        elif any(word in old_lower or word in new_lower for word in ['reference', 'citation', 'bibliography']):
            change.change_category = "References"
        else:
            change.change_category = "Content Update"
        
        # Generate detailed description
        if change.change_type == ChangeType.MODIFICATION:
            # Analyze what specifically changed
            old_words = set(change.old_content.split())
            new_words = set(change.new_content.split())
            
            added_words = new_words - old_words
            removed_words = old_words - new_words
            
            if added_words and removed_words:
                change.change_description = f"Modified {change.change_category.lower()}: removed '{', '.join(list(removed_words)[:3])}' and added '{', '.join(list(added_words)[:3])}'"
            elif added_words:
                change.change_description = f"Enhanced {change.change_category.lower()}: added '{', '.join(list(added_words)[:3])}'"
            elif removed_words:
                change.change_description = f"Simplified {change.change_category.lower()}: removed '{', '.join(list(removed_words)[:3])}'"
            else:
                change.change_description = f"Reformatted {change.change_category.lower()}"
                
        elif change.change_type == ChangeType.ADDITION:
            word_count = len(change.new_content.split())
            change.change_description = f"Added new {change.change_category.lower()} ({word_count} words): '{change.new_content[:100]}...'"
            
        elif change.change_type == ChangeType.DELETION:
            word_count = len(change.old_content.split())
            change.change_description = f"Removed {change.change_category.lower()} ({word_count} words): '{change.old_content[:100]}...'"
        
        # Extract section context if available
        context_lines = (change.context_before + "\n" + change.context_after).split('\n')
        for line in context_lines:
            line_clean = line.strip()
            if line_clean and (line_clean.isupper() or line_clean.startswith('#') or 'section' in line_clean.lower()):
                change.section_context = line_clean[:100]
                break
        
        return change
    
    def get_change_summary(self, changes: List[Change]) -> Dict[str, int]:
        """
        Get a summary of changes by type.
        
        Args:
            changes (List[Change]): List of changes
            
        Returns:
            Dict[str, int]: Summary of changes by type
        """
        summary = {
            ChangeType.ADDITION.value: 0,
            ChangeType.DELETION.value: 0,
            ChangeType.MODIFICATION.value: 0
        }
        
        for change in changes:
            summary[change.change_type.value] += 1
        
        return summary
    
    def calculate_similarity(self, old_text: str, new_text: str) -> float:
        """
        Calculate similarity ratio between two texts.
        
        Args:
            old_text (str): Original text
            new_text (str): New text
            
        Returns:
            float: Similarity ratio (0.0 to 1.0)
        """
        return difflib.SequenceMatcher(None, old_text, new_text).ratio()
    
    def get_comprehensive_summary(self, changes: List[Change]) -> Dict[str, Any]:
        """
        Get a comprehensive summary of all changes with detailed analysis.
        
        Args:
            changes (List[Change]): List of changes to analyze
            
        Returns:
            Dict[str, Any]: Comprehensive summary with categories and descriptions
        """
        summary = {
            'total_changes': len(changes),
            'change_types': self.get_change_summary(changes),
            'categories': {},
            'detailed_descriptions': [],
            'significant_changes': [],
            'minor_changes': []
        }
        
        # Categorize changes
        for change in changes:
            category = change.change_category or "Uncategorized"
            if category not in summary['categories']:
                summary['categories'][category] = 0
            summary['categories'][category] += 1
            
            # Add detailed description
            summary['detailed_descriptions'].append({
                'line': change.line_number,
                'type': change.change_type.value,
                'category': category,
                'description': change.get_detailed_description(),
                'section': change.section_context
            })
            
            # Classify as significant or minor
            word_count = len((change.old_content + " " + change.new_content).split())
            if word_count > 10 or change.change_category in ["Protocol/Methodology", "Results/Findings"]:
                summary['significant_changes'].append(change)
            else:
                summary['minor_changes'].append(change)
        
        return summary


if __name__ == "__main__":
    # Test the comparator
    comparator = DocumentComparator()
    
    old_text = "This is line 1\nThis is line 2\nThis is line 3"
    new_text = "This is line 1\nThis is modified line 2\nThis is line 3\nThis is new line 4"
    
    changes = comparator.compare_documents(old_text, new_text)
    
    print("Changes found:")
    for change in changes:
        print(change)
    
    print("\nSummary:", comparator.get_change_summary(changes))
    print("Similarity:", comparator.calculate_similarity(old_text, new_text))