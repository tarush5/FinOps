import openpyxl
from openpyxl.styles import Font, PatternFill

class ExcelGenerator:
    def __init__(self, filename):
        self.wb = openpyxl.Workbook()
        self.filename = filename
        
    def generate(self, data):
        # Create 8 tabs
        tabs = [
            "Executive Summary", "Matched", "Mismatched", "Missing", 
            "Duplicates", "Exceptions", "Validation Errors", "Audit Log"
        ]
        
        # Remove default sheet
        if "Sheet" in self.wb.sheetnames:
            self.wb.remove(self.wb["Sheet"])
            
        for tab in tabs:
            ws = self.wb.create_sheet(title=tab)
            ws.append(["ID", "Description", "Value"])
            for row in data.get(tab, []):
                ws.append(row)
                
            header_font = Font(bold=True)
            for cell in ws["1:1"]:
                cell.font = header_font
                
        self.wb.save(self.filename)
        return self.filename
