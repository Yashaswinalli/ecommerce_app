from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from .models import OrderItem, Order
from .forms import OrderCreateForm
from cart.cart import CartManager

def order_create(request):
    cart = CartManager(request)
    if len(cart) == 0:
        return redirect('product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            else:
                # Handle guest checkout or force login? Requirements say "User Module... Login... Role based access".
                # "The application must include a User Module where customers can register, login..."
                # "The Cart and Checkout Module... converts cart items into an order."
                # Does not explicitly say guest checkout. I'll assume login required for now or make it optional if User is nullable.
                # My Order model has `user = models.ForeignKey(..., on_delete=models.CASCADE)`. So user is required unless I made it null=True.
                # I'll check model. It's NOT null=True. So Login is required.
                return redirect('login') 
            
            order.save()
            for item in cart:
                OrderItem.objects.create(order=order,
                                         product=item['product'],
                                         price=item['price'],
                                         quantity=item['quantity'])
            
            # Send order confirmation email
            from utils import send_email_async
            send_email_async(
                f'Order Confirmation #{order.id}',
                f'Hi {order.first_name},\n\nYour order #{order.id} has been placed successfully.\nTotal: ${cart.get_total_price()}',
                [order.email]
            )
            
            cart.clear()
            # Launch asynchronous task to send email (TODO)
            # request.session['order_id'] = order.id # Store for payment
            return redirect('payment_process', order_id=order.id)
    else:
        initial_data = {}
        if request.user.is_authenticated:
            initial_data = {
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email,
            }
            if hasattr(request.user, 'profile'):
                 initial_data['address'] = request.user.profile.address
        
        form = OrderCreateForm(initial=initial_data)
    return render(request, 'orders/create.html', {'cart': cart, 'form': form})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/history.html', {'orders': orders})

@staff_member_required
def admin_order_dashboard(request):
    orders = Order.objects.all()
    return render(request, 'orders/dashboard.html', {'orders': orders})

def payment_process(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        # Simulate payment
        import random
        success = random.choice([True, True, True, False]) # 75% success
        if success:
            order.paid = True
            order.save()
            return render(request, 'orders/payment_success.html', {'order': order})
        else:
            return render(request, 'orders/payment_failed.html', {'order': order})
            
    return render(request, 'orders/payment.html', {'order': order})
