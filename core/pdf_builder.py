import uuid
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from lorem_text import lorem


def generate_pdf(file_path: str, target_size: int, mode="fast"):
    target_size = int(target_size)

    if mode == "fast":
        generate_fast(file_path, target_size)
    else:
        generate_pretty(file_path, target_size)


def generate_fast(file_path, target_size):
    c = canvas.Canvas(file_path, pagesize=letter)

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 750, f"Lorem {uuid.uuid4().hex[:8]}")

    c.setFont("Helvetica", 10)
    for i in range(5):
        c.drawString(50, 730 - i * 15, lorem.sentence())

    c.save()
    pad_file(file_path, target_size)


def generate_pretty(file_path, target_size):
    c = canvas.Canvas(file_path, pagesize=letter)

    y = 750

    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "Lorem Document")

    y -= 40
    c.setFont("Helvetica", 11)

    for _ in range(20):
        c.drawString(50, y, lorem.sentence())
        y -= 15

        if y < 50:
            c.showPage()
            y = 750

    c.save()
    pad_file(file_path, target_size)


def pad_file(file_path, target_size):
    target_size = int(target_size)
    current_size = int(os.path.getsize(file_path))

    remaining = max(0, target_size - current_size)

    if remaining > 0:
        with open(file_path, "ab") as f:
            f.write(b"0" * remaining)
