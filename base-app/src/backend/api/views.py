from rest_framework import viewsets, status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from .models import User, Product, Order, OrderItem, Cart
from .serializers import UserSerializer, ProductSerializer, OrderSerializer, CartSerializer

def health_check(request):
    return JsonResponse({'status': 'healthy'}, status=200)

class LoginView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        user = authenticate(username=email, password=password)
        if user:
            login(request, user)
            return Response({'success': True, 'user': UserSerializer(user).data})
        return Response({'success': False, 'error': 'Invalid credentials'}, status=400)

class SignupView(APIView):
    permission_classes = [permissions.AllowAny]
    
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            user.set_password(request.data.get('password'))
            user.save()
            login(request, user)
            return Response({'success': True, 'user': UserSerializer(user).data}, status=201)
        return Response(serializer.errors, status=400)

class UserProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        return Response(UserSerializer(request.user).data)

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        queryset = Product.objects.all()
        search = self.request.query_params.get('q', None)
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset

class CartView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        return Response(CartSerializer(cart).data)
    
    def post(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        items = cart.items
        product_id = request.data.get('product_id')
        if not any(item['product_id'] == product_id for item in items):
            items.append({'product_id': product_id, 'quantity': 1})
            cart.items = items
            cart.save()
        return Response(CartSerializer(cart).data)
    
    def delete(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        product_id = request.query_params.get('product_id')
        cart.items = [i for i in cart.items if i['product_id'] != product_id]
        cart.save()
        return Response(CartSerializer(cart).data)

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)
    
    def create(self, request):
        cart = Cart.objects.get(user=request.user)
        if not cart.items:
            return Response({'error': 'Cart is empty'}, status=400)
        total = 0
        order = Order.objects.create(user=request.user, total_amount=0, status='completed')
        for item in cart.items:
            product = Product.objects.get(id=item['product_id'])
            total += float(product.price) * item['quantity']
            OrderItem.objects.create(order=order, product=product, quantity=item['quantity'])
        order.total_amount = total
        order.save()
        cart.items = []
        cart.save()
        return Response(OrderSerializer(order).data, status=201)