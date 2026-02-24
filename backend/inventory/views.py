from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, F
from .models import Category, Product, StockMovement
from .serializers import CategorySerializer, ProductSerializer, StockMovementSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all()
        search = self.request.query_params.get('search', None)
        category = self.request.query_params.get('category', None)

        if search:
            queryset = queryset.filter(name__icontains=search)
        if category:
            queryset = queryset.filter(category_id=category)

        return queryset

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        products = Product.objects.filter(quantity__lte=F('minimum_stock'))
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        total_products = Product.objects.count()
        total_categories = Category.objects.count()
        low_stock_count = Product.objects.filter(
            quantity__lte=F('minimum_stock')
        ).count()
        total_stock_value = Product.objects.aggregate(
            total=Sum(F('price') * F('quantity'))
        )['total'] or 0

        return Response({
            'total_products': total_products,
            'total_categories': total_categories,
            'low_stock_count': low_stock_count,
            'total_stock_value': float(total_stock_value),
        })


class StockMovementViewSet(viewsets.ModelViewSet):
    queryset = StockMovement.objects.all().order_by('-created_at')
    serializer_class = StockMovementSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        movement = serializer.save()

        product = movement.product
        if movement.movement_type == 'IN':
            product.quantity += movement.quantity
        else:
            product.quantity -= movement.quantity
        product.save()

        return Response(serializer.data, status=status.HTTP_201_CREATED)