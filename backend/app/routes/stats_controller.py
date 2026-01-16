from flask import Blueprint, render_template, jsonify
from app.db.list_service import ListService
from app.db.item_service import ItemService
from app.db.share_service import ShareService
from datetime import datetime

stats_bp = Blueprint('stats', __name__)

@stats_bp.route('/embed/list/<list_id>/stats')
def list_stats_embed(list_id):
    """
    Endpoint pour afficher les statistiques d'une liste sous forme de page HTML
    Conçu pour être intégré dans une iframe
    """
    try:
        list_data = ListService.find_by_id(list_id)
        if not list_data:
            return render_template('error.jinja', message="Liste introuvable"), 404
        
        items = ItemService.find_by_list(list_id)
        shared_users = ShareService.get_shared_users(list_id)
        total_items = len(items)
        
        prices = []
        for item in items:
            price = item.get('price')
            if price:
                try:
                    if isinstance(price, str):
                        price = price.replace(' ', '').replace(',', '.')
                        prices.append(float(price))
                    else:
                        prices.append(float(price))
                except (ValueError, TypeError):
                    pass
        
        total_price = round(sum(prices), 2) if prices else 0
        average_price = round(total_price / len(prices), 2) if prices else 0
                
        participants = len(shared_users) + 1  # +1 pour le propriétaire
        
        # Préparer les données pour le template
        context = {
            'list_name': list_data.get('name', ''),
            'total_items': total_items,
            'participants': participants,
            'average_price': average_price,
            'total_price': total_price,
            'current_date': datetime.now().strftime('%d/%m/%Y à %H:%M')
        }
        
        return render_template('stats_embed.jinja', **context)
    
    except Exception as e:
        print(f"Erreur lors de la génération des stats: {e}")
        return jsonify({'error': str(e)}), 500
