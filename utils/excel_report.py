from openpyxl import Workbook

class ExcelReport:
    def __init__(self):
        self.wb = Workbook()
        self.ws = self.wb.active
        self.ws.title = "Test Results"
        self.ws.append(["Scenario Name", "Result"])

    def write_result(self, scenario, result):
        self.ws.append([scenario, result])

    def save(self):
        self.wb.save("Automation_Report.xlsx")
