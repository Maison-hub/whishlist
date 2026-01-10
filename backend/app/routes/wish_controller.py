from flask import Blueprint, send_file
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import green, red
import io
from datetime import datetime

wish_bp = Blueprint("wish", __name__, url_prefix="/wishes")



@wish_bp.route("/export/pdf", methods=["GET"])
def export_wishlist_pdf():
    # TODO : par user connecté
    user_id = 1

    # TODO : remplacer par DB
    wishes = [
        {"text": "Casque audio", "done": False},
        {"text": "Livre Python", "done": True},
        {"text": "Clavier mécanique", "done": False},
    ]
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, 820, "Ma Wishlist")

    pdf.setFont("Helvetica", 10)
    pdf.drawString(50, 800, f"Export du {datetime.now().strftime('%d/%m/%Y')}")
    y = 760
    for wish in wishes:
        pdf.setFillColor(green if wish["done"] else red)
        status = "✔" if wish["done"] else "✗"
        pdf.drawString(50, y, f"{status} {wish['text']}")
        y -= 20

        if y < 50:
            pdf.showPage()
            y = 800

    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="wishlist.pdf",
        mimetype="application/pdf"
    )
