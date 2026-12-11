from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Product, Order, OrderItem
from django.db import IntegrityError

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

def login_page(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request,form.get_user())
            return redirect('product_list')
    else:
            form = AuthenticationForm()
    return render(request,'products/login.html',{'form': form})

def register_page(request):
     if request.method == 'POST':
          form = UserCreationForm(request.POST)
          if form.is_valid():
               try:
                   form.save() 
                   return redirect('login')
               except IntegrityError:
                    form.add_error('username', 'Username already exists. please choose another.' 
                                   )
               
     else:
          form = UserCreationForm()
     return render(request,'products/register.html', {'form': form})

def add_to_cart(request,product_id):
     product=Product.objects.get(id=product_id)
     cart = request.session.get('cart', {})
     product_id = str(product_id)

     if product_id in cart:
          cart[product_id] += 1
     else:
          cart[product_id] = 1
     request.session['cart'] = cart
     return redirect('view_cart')

def view_cart(request):
     cart = request.session.get('cart', {})
     cart_items = []
     total = 0

     for product_id, quantity in cart.items():
          product = Product.objects.get(id=int(product_id))
          item_total = product.price * quantity
          total += item_total

          cart_items.append({
               'product': product,
               'quantity': quantity,
               'item_total':
               item_total,})
     return render(request,'products/cart.html', {'cart_items': cart_items,'total': total,     
     })
def remove_from_cart(request,product_id):
     cart = request.session.get('cart', {})

     product_id = str(product_id)
     if product_id in cart:
          del cart[product_id]

     request.session['cart'] = cart
     return redirect('view_cart')
def order_history(request):
     orders = Order.objects.all().order_by('-order_date')
     return render(request,'products/order_history.html', {'orders': orders}) 
@login_required  
def checkout(request):
     cart = request.session.get('cart', {})
     cart_items = []
     total = 0
     for product_id, quantity in cart.items():
          product=Product.objects.get(id=int(product_id))
          item_total = product.price * quantity
          total += item_total
          cart_items.append({'product': product,
                             'quantity': quantity,
                             'item_total': item_total,})
     if request.method =='POST' and cart_items:
          name = request.POST.get('name')
          phone = request.POST.get('phone')
          address = request.POST.get('address')
          order = Order.objects.create(customer_name=name,phone=phone,address=address,total_amount=total)
          for item in cart_items:
               OrderItem.objects.create(order=order,
                                        product=item['product'],
                                        quantity=item['quantity'],
                                        price=item['product'].price)
          request.session['cart']={}
          return render(request,'products/order_success.html')
          
     return render(request,'products/checkout.html', {'cart_items': cart_items,
                                                     'total': total,})
def cancel_order(request, order_id):
     order = Order.objects.get(id=order_id)
     order.order_status = "Cancelled"
     order.save()
     return redirect('order_history')                          
