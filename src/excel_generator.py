"""
Excel Report Generator Module

This module provides functionality to generate Excel reports with change tracking
between different versions of PDF documents.
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
from typing import List, Dict, Any
from datetime import datetime
import os

from diff_detector import Change, ChangeType


class ExcelReportGenerator:
    """Class to generate Excel reports for document changes."""
    
    def __init__(self):
        """Initialize the Excel report generator."""
        self.color_scheme = {
            ChangeType.ADDITION: "90EE90",      # Light Green
            ChangeType.DELETION: "FFB6C1",     # Light Pink
            ChangeType.MODIFICATION: "FFE4B5"   # Moccasin (Light Orange)
        }
    
    def generate_change_report(self, all_changes: Dict[str, List[Change]], 
                             output_file: str = "pdf_changes_report.xlsx") -> str:
        """
        Generate a comprehensive Excel report of all changes.
        
        Args:
            all_changes (Dict[str, List[Change]]): Dictionary mapping version transitions to changes
            output_file (str): Output Excel file path
            
        Returns:
            str: Path to the generated Excel file
        """
        workbook = Workbook()
        
        # Remove default worksheet
        workbook.remove(workbook.active)
        
        # Create summary sheet
        self._create_summary_sheet(workbook, all_changes)
        
        # Create detailed changes sheet
        self._create_detailed_changes_sheet(workbook, all_changes)
        
        # Create change descriptions sheet (NEW)
        self._create_change_descriptions_sheet(workbook, all_changes)
        
        # Create category analysis sheet (NEW)
        self._create_category_analysis_sheet(workbook, all_changes)
        
        # Create version comparison matrix
        self._create_comparison_matrix_sheet(workbook, all_changes)
        
        # Create statistics sheet
        self._create_statistics_sheet(workbook, all_changes)
        
        # Save the workbook
        workbook.save(output_file)
        
        print(f"Excel report generated: {output_file}")
        return output_file
    
    def _create_summary_sheet(self, workbook: Workbook, all_changes: Dict[str, List[Change]]) -> None:
        """Create summary sheet with high-level statistics."""
        ws = workbook.create_sheet("Summary", 0)
        
        # Title
        ws['A1'] = "PDF Document Changes Summary Report"
        ws['A1'].font = Font(size=16, bold=True)
        ws['A2'] = f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        # Summary statistics
        row = 4
        ws[f'A{row}'] = "Version Transition"
        ws[f'B{row}'] = "Total Changes"
        ws[f'C{row}'] = "Additions"
        ws[f'D{row}'] = "Deletions"
        ws[f'E{row}'] = "Modifications"
        
        # Style header row
        for col in ['A', 'B', 'C', 'D', 'E']:
            cell = ws[f'{col}{row}']
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        
        row += 1
        total_all_changes = 0
        total_additions = 0
        total_deletions = 0
        total_modifications = 0
        
        for transition, changes in all_changes.items():
            additions = sum(1 for c in changes if c.change_type == ChangeType.ADDITION)
            deletions = sum(1 for c in changes if c.change_type == ChangeType.DELETION)
            modifications = sum(1 for c in changes if c.change_type == ChangeType.MODIFICATION)
            total_changes = len(changes)
            
            ws[f'A{row}'] = transition
            ws[f'B{row}'] = total_changes
            ws[f'C{row}'] = additions
            ws[f'D{row}'] = deletions
            ws[f'E{row}'] = modifications
            
            total_all_changes += total_changes
            total_additions += additions
            total_deletions += deletions
            total_modifications += modifications
            
            row += 1
        
        # Add totals row
        row += 1
        ws[f'A{row}'] = "TOTAL"
        ws[f'B{row}'] = total_all_changes
        ws[f'C{row}'] = total_additions
        ws[f'D{row}'] = total_deletions
        ws[f'E{row}'] = total_modifications
        
        # Style totals row
        for col in ['A', 'B', 'C', 'D', 'E']:
            cell = ws[f'{col}{row}']
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")
        
        # Auto-adjust column widths
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    def _create_detailed_changes_sheet(self, workbook: Workbook, all_changes: Dict[str, List[Change]]) -> None:
        """Create detailed changes sheet with all change information."""
        ws = workbook.create_sheet("Detailed Changes", 1)
        
        # Headers
        headers = [
            "Version Transition", "Change Type", "Category", "Line Number", 
            "Change Description", "Old Content", "New Content", 
            "Section Context", "Context Before", "Context After"
        ]
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        
        row = 2
        for transition, changes in all_changes.items():
            for change in changes:
                ws.cell(row=row, column=1, value=transition)
                ws.cell(row=row, column=2, value=change.change_type.value)
                ws.cell(row=row, column=3, value=change.change_category)
                ws.cell(row=row, column=4, value=change.line_number)
                ws.cell(row=row, column=5, value=change.get_detailed_description())
                ws.cell(row=row, column=6, value=change.old_content)
                ws.cell(row=row, column=7, value=change.new_content)
                ws.cell(row=row, column=8, value=change.section_context)
                ws.cell(row=row, column=9, value=change.context_before)
                ws.cell(row=row, column=10, value=change.context_after)
                
                # Color code based on change type
                if change.change_type in self.color_scheme:
                    fill_color = self.color_scheme[change.change_type]
                    for col in range(1, 11):
                        ws.cell(row=row, column=col).fill = PatternFill(
                            start_color=fill_color, end_color=fill_color, fill_type="solid"
                        )
                
                row += 1
        
        # Auto-adjust column widths
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            adjusted_width = min(max_length + 2, 100)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    def _create_change_descriptions_sheet(self, workbook: Workbook, all_changes: Dict[str, List[Change]]) -> None:
        """Create a sheet with readable change descriptions."""
        ws = workbook.create_sheet("Change Descriptions", 2)
        
        # Title
        ws['A1'] = "Detailed Change Descriptions"
        ws['A1'].font = Font(size=14, bold=True)
        
        row = 3
        for transition, changes in all_changes.items():
            # Add transition header
            ws[f'A{row}'] = f"Changes from {transition}"
            ws[f'A{row}'].font = Font(size=12, bold=True)
            ws[f'A{row}'].fill = PatternFill(start_color="E6E6FA", end_color="E6E6FA", fill_type="solid")
            row += 1
            
            # Add change descriptions
            for i, change in enumerate(changes, 1):
                ws[f'A{row}'] = f"{i}."
                ws[f'B{row}'] = change.get_detailed_description()
                ws[f'C{row}'] = f"Category: {change.change_category}"
                ws[f'D{row}'] = f"Line: {change.line_number}"
                
                # Add section context if available
                if change.section_context:
                    ws[f'E{row}'] = f"Section: {change.section_context}"
                
                # Color code by change type
                if change.change_type in self.color_scheme:
                    fill_color = self.color_scheme[change.change_type]
                    for col in range(1, 6):
                        ws.cell(row=row, column=col).fill = PatternFill(
                            start_color=fill_color, end_color=fill_color, fill_type="solid"
                        )
                
                row += 1
            
            row += 1  # Add space between transitions
        
        # Auto-adjust column widths
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            adjusted_width = min(max_length + 2, 150)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    def _create_category_analysis_sheet(self, workbook: Workbook, all_changes: Dict[str, List[Change]]) -> None:
        """Create a sheet analyzing changes by category."""
        ws = workbook.create_sheet("Category Analysis", 3)
        
        # Title
        ws['A1'] = "Changes by Category Analysis"
        ws['A1'].font = Font(size=14, bold=True)
        
        # Collect all categories
        category_stats = {}
        all_change_list = []
        for changes in all_changes.values():
            all_change_list.extend(changes)
        
        for change in all_change_list:
            category = change.change_category or "Uncategorized"
            if category not in category_stats:
                category_stats[category] = {
                    'total': 0,
                    'additions': 0,
                    'deletions': 0,
                    'modifications': 0,
                    'examples': []
                }
            
            category_stats[category]['total'] += 1
            category_stats[category][change.change_type.value.lower() + 's'] += 1
            
            # Keep first 3 examples
            if len(category_stats[category]['examples']) < 3:
                category_stats[category]['examples'].append(change.get_detailed_description()[:100])
        
        # Create category summary table
        row = 3
        headers = ['Category', 'Total Changes', 'Additions', 'Deletions', 'Modifications', 'Example Changes']
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=row, column=col, value=header)
            cell.font = Font(bold=True)
            cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        
        row += 1
        for category, stats in sorted(category_stats.items(), key=lambda x: x[1]['total'], reverse=True):
            ws.cell(row=row, column=1, value=category)
            ws.cell(row=row, column=2, value=stats['total'])
            ws.cell(row=row, column=3, value=stats['additions'])
            ws.cell(row=row, column=4, value=stats['deletions'])
            ws.cell(row=row, column=5, value=stats['modifications'])
            ws.cell(row=row, column=6, value='; '.join(stats['examples']))
            row += 1
        
        # Add category descriptions
        row += 2
        ws[f'A{row}'] = "Category Descriptions:"
        ws[f'A{row}'].font = Font(bold=True)
        row += 1
        
        category_descriptions = {
            "Version Information": "Changes to version numbers, revision dates, or document versioning",
            "Date/Time Information": "Updates to dates, timestamps, or temporal references",
            "Document Structure": "Changes to page numbers, sections, chapters, or document organization",
            "Protocol/Methodology": "Modifications to procedures, methods, or protocols",
            "Results/Findings": "Changes to results, outcomes, findings, or conclusions",
            "References": "Updates to citations, bibliography, or reference materials",
            "Content Update": "General content modifications not fitting other categories"
        }
        
        for category, description in category_descriptions.items():
            if category in category_stats:
                ws[f'A{row}'] = f"• {category}:"
                ws[f'B{row}'] = description
                row += 1
        
        # Auto-adjust column widths
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            adjusted_width = min(max_length + 2, 200)
            ws.column_dimensions[column_letter].width = adjusted_width

    def _create_comparison_matrix_sheet(self, workbook: Workbook, all_changes: Dict[str, List[Change]]) -> None:
        """Create a matrix showing changes between all version pairs."""
        ws = workbook.create_sheet("Version Matrix", 4)
        
        # Extract version names
        versions = set()
        for transition in all_changes.keys():
            parts = transition.split(' → ')
            if len(parts) == 2:
                versions.update(parts)
        
        versions = sorted(list(versions))
        
        # Create matrix headers
        ws.cell(row=1, column=1, value="From \\ To")
        for col, version in enumerate(versions, 2):
            ws.cell(row=1, column=col, value=version)
        
        for row, from_version in enumerate(versions, 2):
            ws.cell(row=row, column=1, value=from_version)
        
        # Fill matrix with change counts
        for transition, changes in all_changes.items():
            parts = transition.split(' → ')
            if len(parts) == 2:
                from_version, to_version = parts
                try:
                    from_row = versions.index(from_version) + 2
                    to_col = versions.index(to_version) + 2
                    ws.cell(row=from_row, column=to_col, value=len(changes))
                except ValueError:
                    continue
        
        # Style the matrix
        for row in range(1, len(versions) + 2):
            for col in range(1, len(versions) + 2):
                cell = ws.cell(row=row, column=col)
                if row == 1 or col == 1:
                    cell.font = Font(bold=True)
                    cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    def _create_statistics_sheet(self, workbook: Workbook, all_changes: Dict[str, List[Change]]) -> None:
        """Create statistics sheet with additional analysis."""
        ws = workbook.create_sheet("Statistics", 5)
        
        # Title
        ws['A1'] = "Change Statistics and Analysis"
        ws['A1'].font = Font(size=14, bold=True)
        
        row = 3
        
        # Change type distribution
        ws[f'A{row}'] = "Change Type Distribution:"
        ws[f'A{row}'].font = Font(bold=True)
        row += 1
        
        all_change_list = []
        for changes in all_changes.values():
            all_change_list.extend(changes)
        
        change_counts = {
            ChangeType.ADDITION.value: 0,
            ChangeType.DELETION.value: 0,
            ChangeType.MODIFICATION.value: 0
        }
        
        for change in all_change_list:
            change_counts[change.change_type.value] += 1
        
        total_changes = len(all_change_list)
        
        for change_type, count in change_counts.items():
            percentage = (count / total_changes * 100) if total_changes > 0 else 0
            ws[f'A{row}'] = f"{change_type}:"
            ws[f'B{row}'] = count
            ws[f'C{row}'] = f"{percentage:.1f}%"
            row += 1
        
        row += 2
        
        # Version evolution summary
        ws[f'A{row}'] = "Version Evolution Summary:"
        ws[f'A{row}'].font = Font(bold=True)
        row += 1
        
        ws[f'A{row}'] = "Total number of version transitions:"
        ws[f'B{row}'] = len(all_changes)
        row += 1
        
        ws[f'A{row}'] = "Total changes across all versions:"
        ws[f'B{row}'] = total_changes
        row += 1
        
        if all_changes:
            avg_changes = total_changes / len(all_changes)
            ws[f'A{row}'] = "Average changes per transition:"
            ws[f'B{row}'] = f"{avg_changes:.1f}"
        
        # Auto-adjust column widths
        for column in ws.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width


if __name__ == "__main__":
    # Test the report generator
    from diff_detector import Change, ChangeType
    
    # Create sample changes
    sample_changes = {
        "v1.0.0 → v2.0.4": [
            Change(ChangeType.ADDITION, 10, "", "New line added", "Context before", "Context after"),
            Change(ChangeType.MODIFICATION, 15, "Old text", "New text", "Context before", "Context after")
        ],
        "v2.0.4 → v3.0.21": [
            Change(ChangeType.DELETION, 20, "Deleted line", "", "Context before", "Context after")
        ]
    }
    
    generator = ExcelReportGenerator()
    output_file = generator.generate_change_report(sample_changes, "test_report.xlsx")
    print(f"Test report generated: {output_file}")