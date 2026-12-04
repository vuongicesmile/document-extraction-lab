"""PDF mẫu tự sinh, không chứa dữ liệu riêng tư hoặc cần tải từ bên ngoài."""

from io import BytesIO

from reportlab.pdfgen.canvas import Canvas


def nested_pdf():
    # Bảng con có lưới độc lập trong ô Details; Region=North thuộc hàng cha.
    out = BytesIO()
    canvas = Canvas(out, pagesize=(600, 600))
    for x in (40, 180, 550):
        canvas.line(x, 200, x, 500)
    for y in (200, 460, 500):
        canvas.line(40, y, 550, y)
    for x, y, text in ((50, 475, "Region"), (190, 475, "Details"), (50, 420, "North")):
        canvas.drawString(x, y, text)
    for x in (210, 350, 510):
        canvas.line(x, 260, x, 410)
    for y in (260, 310, 360, 410):
        canvas.line(210, y, 510, y)
    for y, label, value in (
        (380, "Product", "USD"),
        (330, "Aurora", "417"),
        (280, "Nova", "26.75"),
    ):
        canvas.drawString(220, y, label)
        canvas.drawString(360, y, value)
    canvas.save()
    return out.getvalue()
