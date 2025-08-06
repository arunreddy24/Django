from rest_framework import serializers
from .models import Game, TopUpProduct, TopUpOrder


class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = ['id', 'name', 'game_id', 'is_active']


class TopUpProductSerializer(serializers.ModelSerializer):
    game = GameSerializer(read_only=True)
    
    class Meta:
        model = TopUpProduct
        fields = ['id', 'game', 'name', 'price', 'in_game_currency']


class TopUpOrderSerializer(serializers.ModelSerializer):
    product = TopUpProductSerializer(read_only=True)
    
    class Meta:
        model = TopUpOrder
        fields = ['id', 'user_email', 'product', 'status', 'created_at']
        read_only_fields = ['created_at']


class TopUpRequestSerializer(serializers.Serializer):
    gamename = serializers.CharField(max_length=255)
    game_id = serializers.CharField(max_length=100)
    product_name = serializers.CharField(max_length=255)
    product_id = serializers.IntegerField()
    product_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    user_email = serializers.EmailField()
    payment_status = serializers.CharField(max_length=20) 