from django.shortcuts import render, get_object_or_404, redirect
from .forms import ShopForm
from first_app.models import Shop
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages

# ===============================
# Trang chính
# ===============================
def index(request):
    return render(request, 'index.html')

def shop(request):
    accShop = Shop.objects.all()
    cart = request.session.get('cart', {})
    cart_count = sum(v for v in cart.values() if isinstance(v, int))
    context = {
        'accShop': accShop,
        'title': Shop,
        'cart_count': cart_count
    }
    return render(request, 'shop.html', context)

def about(request):
    return render(request, 'about.html')

def thankyou(request):
    return render(request, 'thankyou.html')


# ===============================
# Shop CRUD
# ===============================
def shop_detail(request, pk):
    shop = Shop.objects.get(pk=pk)
    accShop = Shop.objects.exclude(pk=pk)

    return render(request, 'shop_detail.html', {
        'shop': shop,
        'accShop': accShop,
    })


def add_shop(request):
    if request.method == 'POST':
        form = ShopForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('shop')
    else:
        form = ShopForm()
    return render(request, 'shop_form.html', {'form': form, 'title': 'Add Product'})

def edit_shop(request, pk):
    product = get_object_or_404(Shop, pk=pk)
    if request.method == 'POST':
        form = ShopForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('shop')
    else:
        form = ShopForm(instance=product)
    return render(request, 'shop_form.html', {'form': form, 'title': 'Edit Product'})

def delete_shop(request, pk):
    product = get_object_or_404(Shop, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('shop')
    return render(request, 'shop_confirm_delete.html', {'product': product})


# ===============================
# Giỏ hàng
# ===============================
def add_to_cart(request, product_id):
    product = get_object_or_404(Shop, id=product_id)
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': float(product.price),
            'image': product.image,
            'quantity': 1
        }
    request.session['cart'] = cart
    return redirect(request.META.get('HTTP_REFERER', 'shop'))

def view_cart(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['quantity'] for item in cart.values() if isinstance(item, dict))
    return render(request, 'checkout.html', {'cart': cart, 'total': total})

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
    return redirect('checkout')

@csrf_exempt
def place_order(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        address = request.POST.get('address')
        city = request.POST.get('city')

        request.session['cart'] = {}  # Xóa cart sau khi đặt
        return redirect('thankyou')
    return redirect('checkout')


# ===============================
# Checkout
# ===============================
def checkout(request):
    cart = request.session.get('cart', {})
    total = sum(item['price'] * item['quantity'] for item in cart.values() if isinstance(item, dict))
    return render(request, 'checkout.html', {'cart': cart, 'total': total})


# ===============================
# Login / Register / Logout
# ===============================
def login_register_view(request):
    if request.method == "POST":
        form_type = request.POST.get('form_type')

        # --------------------- SIGN UP ---------------------
        if form_type == "signup":
            username = request.POST.get('username').strip()
            email = request.POST.get('email').strip()
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')

            if password != confirm_password:
                messages.error(request, "Passwords do not match")
            elif User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists")
            elif User.objects.filter(email=email).exists():
                messages.error(request, "Email already exists")
            else:
                User.objects.create_user(username=username, email=email, password=password)
                messages.success(request, "Account created successfully! You can log in now.")
                return redirect('login')

        # --------------------- LOGIN ---------------------
        elif form_type == "login":
            username = request.POST.get('username').strip()
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user:
                auth_login(request, user)
                return redirect('index')
            else:
                messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def logout_view(request):
    auth_logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')
