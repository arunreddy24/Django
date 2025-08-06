from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Game, TopUpProduct, TopUpOrder
from .serializers import TopUpRequestSerializer, TopUpOrderSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def topup_view(request):
    serializer = TopUpRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    data = serializer.validated_data
    
    try:
        # Validate game exists and is active
        game = Game.objects.get(game_id=data['game_id'], is_active=True)
        
        # Validate product exists and is associated with the game
        try:
            product = TopUpProduct.objects.get(
                id=data['product_id'],
                game=game,
                name=data['product_name']
            )
        except TopUpProduct.DoesNotExist:
            return Response(
                {'error': 'Product not found or not associated with the specified game'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Validate price matches
        if product.price != data['product_price']:
            return Response(
                {'error': 'Product price does not match'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create the order
        order = TopUpOrder.objects.create(
            user_email=data['user_email'],
            product=product,
            status=data['payment_status']
        )
        
        order_serializer = TopUpOrderSerializer(order)
        return Response(order_serializer.data, status=status.HTTP_201_CREATED)
        
    except Game.DoesNotExist:
        return Response(
            {'error': 'Game not found or not active'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@login_required
def dashboard_view(request):
    # Top 5 Most Purchased Top-Up Products
    top_products = TopUpProduct.objects.annotate(
        order_count=Count('orders')
    ).order_by('-order_count')[:5]
    
    # Daily Revenue (last 7 days) from successful orders
    seven_days_ago = timezone.now() - timedelta(days=7)
    daily_revenue = TopUpOrder.objects.filter(
        status='success',
        created_at__gte=seven_days_ago
    ).values('created_at__date').annotate(
        daily_total=Sum('product__price')
    ).order_by('created_at__date')
    
    # Failed Payment Count (current month)
    current_month_start = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    failed_payments_count = TopUpOrder.objects.filter(
        status='failed',
        created_at__gte=current_month_start
    ).count()
    
    context = {
        'top_products': top_products,
        'daily_revenue': daily_revenue,
        'failed_payments_count': failed_payments_count,
    }
    
    return render(request, 'topup/dashboard.html', context)
