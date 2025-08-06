from django.core.management.base import BaseCommand
from django.utils import timezone
from topup.models import Game, TopUpProduct, TopUpOrder
from decimal import Decimal


class Command(BaseCommand):
    help = 'Load sample data for testing the Gaming Top-Up Management System'

    def handle(self, *args, **options):
        self.stdout.write('Loading sample data...')
        
        # Create sample games
        games_data = [
            {'name': 'PUBG Mobile', 'game_id': 'pubg123', 'is_active': True},
            {'name': 'Free Fire', 'game_id': 'freefire456', 'is_active': True},
            {'name': 'Call of Duty Mobile', 'game_id': 'codm789', 'is_active': True},
            {'name': 'Garena Free Fire', 'game_id': 'garenaff321', 'is_active': False},
        ]
        
        games = []
        for game_data in games_data:
            game, created = Game.objects.get_or_create(
                game_id=game_data['game_id'],
                defaults=game_data
            )
            games.append(game)
            if created:
                self.stdout.write(f'Created game: {game.name}')
        
        # Create sample products
        products_data = [
            {'game': games[0], 'name': 'UC Pack 500', 'price': Decimal('399.00'), 'in_game_currency': 500},
            {'game': games[0], 'name': 'UC Pack 1000', 'price': Decimal('799.00'), 'in_game_currency': 1000},
            {'game': games[0], 'name': 'UC Pack 2000', 'price': Decimal('1499.00'), 'in_game_currency': 2000},
            {'game': games[1], 'name': 'Diamond Pack 100', 'price': Decimal('299.00'), 'in_game_currency': 100},
            {'game': games[1], 'name': 'Diamond Pack 500', 'price': Decimal('999.00'), 'in_game_currency': 500},
            {'game': games[2], 'name': 'CP Pack 100', 'price': Decimal('199.00'), 'in_game_currency': 100},
            {'game': games[2], 'name': 'CP Pack 500', 'price': Decimal('799.00'), 'in_game_currency': 500},
        ]
        
        products = []
        for product_data in products_data:
            product, created = TopUpProduct.objects.get_or_create(
                name=product_data['name'],
                game=product_data['game'],
                defaults=product_data
            )
            products.append(product)
            if created:
                self.stdout.write(f'Created product: {product.name} for {product.game.name}')
        
        # Create sample orders
        orders_data = [
            {'user_email': 'player1@example.com', 'product': products[0], 'status': 'success'},
            {'user_email': 'player2@example.com', 'product': products[1], 'status': 'success'},
            {'user_email': 'player3@example.com', 'product': products[2], 'status': 'pending'},
            {'user_email': 'player4@example.com', 'product': products[3], 'status': 'failed'},
            {'user_email': 'player5@example.com', 'product': products[4], 'status': 'success'},
            {'user_email': 'player6@example.com', 'product': products[5], 'status': 'success'},
            {'user_email': 'player7@example.com', 'product': products[6], 'status': 'success'},
            {'user_email': 'player8@example.com', 'product': products[0], 'status': 'success'},
            {'user_email': 'player9@example.com', 'product': products[1], 'status': 'failed'},
            {'user_email': 'player10@example.com', 'product': products[2], 'status': 'success'},
        ]
        
        for order_data in orders_data:
            order, created = TopUpOrder.objects.get_or_create(
                user_email=order_data['user_email'],
                product=order_data['product'],
                defaults=order_data
            )
            if created:
                self.stdout.write(f'Created order: {order.user_email} - {order.product.name}')
        
        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!')) 