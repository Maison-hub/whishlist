from flask import Blueprint, request, jsonify,send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.db.list_service import ListService
from app.db.item_service import ItemService
from app.db.share_service import ShareService
from app.db.user_service import UserService
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import io
from reportlab.lib.units import cm
from datetime import datetime

PRIMARY = HexColor("#4F46E5")
SUCCESS = HexColor("#16A34A")
TEXT = HexColor("#111827")
MUTED = HexColor("#6B7280")
BORDER = HexColor("#E5E7EB")

list_controller = Blueprint('list_controller', __name__)


@list_controller.route('/lists', methods=['GET'])
@jwt_required()
def get_lists():
    user_id = int(get_jwt_identity())
    response = {
        'owned_lists': ListService.find_all_by_user(user_id),
        'shared_lists': ShareService.get_shared_lists_for_user(user_id)
    }
    return jsonify(response), 200

@list_controller.route('/lists/<string:list_id>', methods=['GET'])
@jwt_required()
def get_list(list_id):
    user_id = int(get_jwt_identity())
    lst = ListService.find_by_id(list_id)
    if not lst:
        return jsonify({'msg': 'List not found'}), 404
    
    is_owner = lst['user_id'] == user_id

    if lst['user_id'] != user_id and not ShareService.is_list_shared_with_user(list_id, user_id):
        return jsonify({'msg': 'Unauthorized access to this list'}), 403

    # Ajouter les infos du propriétaire
    owner = UserService.find_by_id(lst['user_id'])
    lst['isOwner'] = is_owner
    lst['owner'] = {
        'id': owner['id'],
        'username': owner['username'],
        'email': owner['email'],
        'picture': owner.get('picture')
    } if owner else None
    
    # Optionnel: Ajouter la liste des utilisateurs avec qui c'est partagé
    lst['shared_with'] = ShareService.get_shared_users(list_id)

    return jsonify(lst), 200

@list_controller.route('/lists', methods=['POST'])
@jwt_required()
def create_list():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    name = data.get('name')
    picture = data.get('picture')
    if not name:
        return jsonify({'msg': 'Name is required'}), 400
    new_list = ListService.create(name, user_id, picture)
    return jsonify(new_list), 201

@list_controller.route('/lists/<string:list_id>', methods=['PUT'])
@jwt_required()
def update_list(list_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    name = data.get('name')
    picture = data.get('picture')
    if not name:
        return jsonify({'msg': 'Name is required'}), 400
    updated_list = ListService.update_list(user_id, list_id, name, picture)
    return jsonify(updated_list), 200

# Delete a list
@list_controller.route('/lists/<string:list_id>', methods=['DELETE'])
@jwt_required()
def delete_list(list_id):
    ListService.delete(list_id)
    return jsonify({'msg': 'List deleted'}), 200

@list_controller.route('/lists/export-pdf/<string:list_id>', methods=['GET'])
@jwt_required()
def export_pdf(list_id):
    user_id = int(get_jwt_identity())

    lst = ListService.find_by_id(list_id)
    items = ItemService.find_by_list(list_id)

    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 2 * cm

    pdf.setFillColor(PRIMARY)
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawString(2 * cm, y, "WISHLIST")
    y -= 1 * cm

    pdf.setFont("Helvetica", 14)
    pdf.setFillColor(TEXT)
    pdf.drawString(2 * cm, y, lst["name"])
    y -= 0.6 * cm

    pdf.setFont("Helvetica", 10)
    pdf.setFillColor(MUTED)
    pdf.drawString(2 * cm, y, f"Généré le {datetime.now().strftime('%d/%m/%Y à %H:%M')}")
    y -= 1.2 * cm

    pdf.setStrokeColor(BORDER)
    pdf.line(2 * cm, y, width - 2 * cm, y)
    y -= 1 * cm
    for item in items:
        if y < 5 * cm:
            pdf.showPage()
            y = height - 2 * cm

        is_done = item["is_done"]
        pdf.setStrokeColor(BORDER)
        pdf.roundRect(2 * cm, y - 3.5 * cm, width - 4 * cm, 3 * cm, 10, stroke=1, fill=0)

        pdf.setFont("Helvetica-Bold", 13)
        pdf.setFillColor(SUCCESS if is_done else TEXT)
        status_icon = "✔" if is_done else "☐"
        pdf.drawString(2.5 * cm, y - 1 * cm, f"{status_icon} {item['name']}")

        if item.get("price"):
            pdf.setFont("Helvetica-Bold", 11)
            pdf.drawRightString(width - 2.5 * cm, y - 1 * cm, f"{item['price']} €")

        pdf.setFont("Helvetica", 10)
        pdf.setFillColor(TEXT)
        desc = item.get("description") or "Aucune description"
        pdf.drawString(2.5 * cm, y - 1.7 * cm, desc[:90])

        # Metadata
        pdf.setFont("Helvetica", 9)
        pdf.setFillColor(MUTED)

        created = item.get("created_at")
        if created:
            pdf.drawString(2.5 * cm, y - 2.4 * cm, f"Ajouté le : {created}")

        if is_done:
            done_desc = item.get("done_description")
            if done_desc:
                pdf.drawString(2.5 * cm, y - 2.9 * cm, f"'💬' {done_desc[:80]}")

        y -= 4.2 * cm

    pdf.save()
    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"wishlist_{list_id}.pdf",
        mimetype="application/pdf"
    )


# @list_controller.route('/lists/<int:list_id>/items', methods=['POST'])
# @jwt_required()
# def add_item_to_list(list_id):
#     user_id = get_jwt_identity()
#     data = request.get_json()
#     item_name = data.get('item_name')

#     if not item_name:
#         return jsonify({'msg': 'Item name is required'}), 400

#     item = ListService.add_item_to_list(user_id, list_id, item_name)
#     return jsonify(item), 201
