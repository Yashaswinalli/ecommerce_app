from rest_framework import viewsets, permissions, status, views
from rest_framework.response import Response
from products.models import Product, Category
from orders.models import Order, OrderItem
from .serializers import ProductSerializer, CategorySerializer, OrderSerializer , UserSerializer
from cart.cart import CartManager
from products.models import Product as ProductModel

class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Product.objects.filter(available=True)
    serializer_class = ProductSerializer

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CartAPIView(views.APIView):
    def get(self, request):
        cart = CartManager(request)
        cart_data = []
        for item in cart:
            cart_data.append({
                'product': ProductSerializer(item['product']).data,
                'price': str(item['price']),
                'quantity': item['quantity'],
                'total_price': str(item['total_price'])
            })
        return Response({'cart': cart_data, 'total_price': cart.get_total_price()})

    def post(self, request):
        # Add to cart
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        update = request.data.get('update', False)
        
        try:
            product = ProductModel.objects.get(id=product_id)
        except ProductModel.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)
        
        cart = CartManager(request)
        cart.add(product=product, quantity=quantity, update_quantity=update)
        return Response({'message': 'Cart updated'})

    def delete(self, request):
        # Remove from cart
        product_id = request.data.get('product_id')
        try:
            product = ProductModel.objects.get(id=product_id)
        except ProductModel.DoesNotExist:
             return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

        cart = CartManager(request)
        cart.remove(product)
        return Response({'message': 'Item removed from cart'})
