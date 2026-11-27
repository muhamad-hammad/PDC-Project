from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(__file__).resolve().parent / "PPIT_Project_Report.pdf"


def build_report() -> None:
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], alignment=TA_CENTER, fontSize=22, leading=28, spaceAfter=18))
    styles.add(ParagraphStyle(name="CoverText", parent=styles["Normal"], alignment=TA_CENTER, fontSize=12, leading=18))
    styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontSize=9, leading=12))
    doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=0.65 * inch, leftMargin=0.65 * inch, topMargin=0.6 * inch, bottomMargin=0.6 * inch)
    story = []
    story.extend([
        Spacer(1, 1.0 * inch),
        Paragraph("Parallel Simulation of Unary Arithmetic State Machines", styles["CoverTitle"]),
        Paragraph("Programming for IT (PPIT) Project Report", styles["CoverText"]),
        Spacer(1, 0.35 * inch),
        Paragraph("Group members", styles["Heading2"]),
        Paragraph("Muhammad Hammad (23I-0544)<br/>Muhammad Ayesh (23K-0593)<br/>Usaid Sajid (23K-0654)", styles["CoverText"]),
        Spacer(1, 0.35 * inch),
        Paragraph("Submission deadline: 2 December 2026<br/>Viva: 3 December 2026, 10:00 AM - 12:00 PM", styles["CoverText"]),
        PageBreak(),
    ])
    sections = [
        ("1. Introduction and objectives", "This project is an educational application that demonstrates arithmetic using explicit unary state-machine simulation. Its objectives are to show how tape symbols, head movement, markers, and sequential transitions can implement arithmetic, and how independent jobs can be processed with OpenMP."),
        ("2. Problem statement and proposed solution", "Arithmetic is normally hidden behind built-in operators. The project makes the process visible by representing operands as runs of 1 symbols on a tape. Addition, truncated subtraction, multiplication, division, and modulo are implemented through tape scans and marker restoration. Independent jobs are distributed across OpenMP threads."),
        ("3. Tools and technologies", "C++17, CMake, OpenMP, Python standard-library analysis tools, CSV benchmark output, SVG graphs, GitHub Actions, and PowerShell/Linux benchmark scripts."),
        ("4. Main features and program logic", "Launching the executable without arguments opens an interactive menu. Users can select an arithmetic operation, enter validated operands, view the tape model, run correctness tests, or launch a benchmark. The original test, show, and bench command-line modes remain available for automation."),
    ]
    for heading, body in sections:
        story.extend([Paragraph(heading, styles["Heading1"]), Paragraph(body, styles["BodyText"]), Spacer(1, 10)])
    story.append(Paragraph("Tape symbols", styles["Heading2"]))
    tape_rows = [["Symbol", "Meaning"], ["1", "Unconsumed input or output"], ["x", "Consumed A symbol"], ["y", "Temporary B mark"], ["t", "Trial division mark"], ["# / |", "Separators"], ["_", "Blank extension"]]
    table = Table(tape_rows, colWidths=[1.0 * inch, 4.8 * inch])
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e79")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("GRID", (0, 0), (-1, -1), 0.5, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("PADDING", (0, 0), (-1, -1), 6)]))
    story.extend([table, PageBreak()])
    story.extend([
        Paragraph("5. Screenshots and captions", styles["Heading1"]),
        Paragraph("Replace each placeholder with a screenshot captured after running the final build.", styles["BodyText"]),
    ])
    for label in ["Screenshot 1 - Interactive main menu", "Screenshot 2 - Arithmetic result and final tape", "Screenshot 3 - Correctness tests passing", "Screenshot 4 - Benchmark graphs"]:
        placeholder = Table([[label + "\n\n[Insert verified screenshot here]"]], colWidths=[6.0 * inch], rowHeights=[1.25 * inch])
        placeholder.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 1, colors.grey), ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#555555"))]))
        story.extend([Spacer(1, 8), placeholder])
    story.append(PageBreak())
    story.extend([
        Paragraph("6. Testing", styles["Heading1"]),
        Paragraph("Automated tests cover boundary operands, invalid inputs, tape symbols, all supported operations, seeded random jobs, serial execution, and OpenMP static/dynamic scheduling. The Python analysis tests verify summary calculations and graph generation. The final report must be updated with the actual CTest output and benchmark results from an OpenMP-capable machine.", styles["BodyText"]),
        Paragraph("7. Conclusion and future improvements", styles["Heading1"]),
        Paragraph("The project provides a functional, explainable application that connects programming fundamentals with parallel computing. Future improvements could include a graphical interface, formal transition-table visualization, configurable thread counts, and more detailed experiment metadata.", styles["BodyText"]),
        Paragraph("8. References", styles["Heading1"]),
        Paragraph("PPIT Project Guidelines & Submission Instructions. OpenMP documentation. C++17 standard library documentation. Project source and state-machine documentation in this repository.", styles["BodyText"]),
        Spacer(1, 18),
        Paragraph("Manual completion items are tracked in TODO_MANUAL.txt.", styles["Small"]),
    ])
    doc.build(story)


if __name__ == "__main__":
    build_report()
    print(OUTPUT)
