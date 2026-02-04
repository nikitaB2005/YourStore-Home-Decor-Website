from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum, Count
from django.utils.text import slugify
from functools import wraps
from store.models import UserProfile, Product, Category, Order, OrderItem, Contact


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to access admin panel.')
            return redirect('admin_login')
        try:
            if not request.user.profile.is_admin:
                messages.error(request, 'You do not have admin access.')
                return redirect('home')
        except UserProfile.DoesNotExist:
            messages.error(request, 'You do not have admin access.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_login(request):
    if request.user.is_authenticated:
        try:
            if request.user.profile.is_admin:
                return redirect('admin_dashboard')
        except UserProfile.DoesNotExist:
            pass
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            try:
                if user.profile.is_admin:
                    login(request, user)
                    messages.success(request, f'Welcome back, Admin {user.first_name or user.username}!')
                    return redirect('admin_dashboard')
                else:
                    messages.error(request, 'You do not have admin access.')
            except UserProfile.DoesNotExist:
                messages.error(request, 'You do not have admin access.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'admin_app/login.html')


@admin_required
def admin_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('admin_login')


@admin_required
def dashboard(request):
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_users = User.objects.filter(profile__is_admin=False).count()
    total_revenue = Order.objects.filter(status='delivered').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    recent_orders = Order.objects.all()[:5]
    pending_orders = Order.objects.filter(status='pending').count()
    
    context = {
        'total_products': total_products,
        'total_orders': total_orders,
        'total_users': total_users,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders,
        'pending_orders': pending_orders,
    }
    return render(request, 'admin_app/dashboard.html', context)


@admin_required
def admin_profile(request):
    user_profile = request.user.profile
    
    context = {
        'user_profile': user_profile,
    }
    return render(request, 'admin_app/profile.html', context)


@admin_required
def edit_admin_profile(request):
    user_profile = request.user.profile
    
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.email = request.POST.get('email', '')
        user.save()
        
        user_profile.phone = request.POST.get('phone', '')
        
        if 'profile_picture' in request.FILES:
            user_profile.profile_picture = request.FILES['profile_picture']
        
        user_profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('admin_profile')
    
    context = {
        'user_profile': user_profile,
    }
    return render(request, 'admin_app/edit_profile.html', context)


@admin_required
def admin_change_password(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        if not request.user.check_password(current_password):
            messages.error(request, 'Current password is incorrect.')
            return redirect('admin_change_password')
        
        if new_password != confirm_password:
            messages.error(request, 'New passwords do not match.')
            return redirect('admin_change_password')
        
        if len(new_password) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
            return redirect('admin_change_password')
        
        request.user.set_password(new_password)
        request.user.save()
        update_session_auth_hash(request, request.user)
        messages.success(request, 'Password changed successfully!')
        return redirect('admin_profile')
    
    return render(request, 'admin_app/change_password.html')


# Product Management
@admin_required
def manage_products(request):
    products = Product.objects.all().select_related('category')
    
    context = {
        'products': products,
    }
    return render(request, 'admin_app/products.html', context)


@admin_required
def add_product(request):
    categories = Category.objects.filter(is_active=True)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        category_id = request.POST.get('category')
        description = request.POST.get('description')
        price = request.POST.get('price')
        discount_price = request.POST.get('discount_price') or None
        stock = request.POST.get('stock', 0)
        is_available = request.POST.get('is_available') == 'on'
        is_featured = request.POST.get('is_featured') == 'on'
        image = request.FILES.get('image')
        image2 = request.FILES.get('image2')
        image3 = request.FILES.get('image3')
        
        slug = slugify(name)
        # Ensure unique slug
        counter = 1
        original_slug = slug
        while Product.objects.filter(slug=slug).exists():
            slug = f"{original_slug}-{counter}"
            counter += 1
        
        category = get_object_or_404(Category, id=category_id)
        
        Product.objects.create(
            name=name,
            slug=slug,
            category=category,
            description=description,
            price=price,
            discount_price=discount_price,
            stock=stock,
            is_available=is_available,
            is_featured=is_featured,
            image=image,
            image2=image2,
            image3=image3,
        )
        
        messages.success(request, 'Product added successfully!')
        return redirect('manage_products')
    
    context = {
        'categories': categories,
    }
    return render(request, 'admin_app/product_form.html', context)


@admin_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.filter(is_active=True)
    
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.category = get_object_or_404(Category, id=request.POST.get('category'))
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.discount_price = request.POST.get('discount_price') or None
        product.stock = request.POST.get('stock', 0)
        product.is_available = request.POST.get('is_available') == 'on'
        product.is_featured = request.POST.get('is_featured') == 'on'
        
        if 'image' in request.FILES:
            product.image = request.FILES['image']
        if 'image2' in request.FILES:
            product.image2 = request.FILES['image2']
        if 'image3' in request.FILES:
            product.image3 = request.FILES['image3']
        
        product.save()
        messages.success(request, 'Product updated successfully!')
        return redirect('manage_products')
    
    context = {
        'product': product,
        'categories': categories,
    }
    return render(request, 'admin_app/product_form.html', context)


@admin_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    messages.success(request, 'Product deleted successfully!')
    return redirect('manage_products')


# Category Management
@admin_required
def manage_categories(request):
    categories = Category.objects.all()
    
    context = {
        'all_categories': categories,
    }
    return render(request, 'admin_app/categories.html', context)


@admin_required
def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description', '')
        is_active = request.POST.get('is_active') == 'on'
        image = request.FILES.get('image')
        
        slug = slugify(name)
        # Ensure unique slug
        counter = 1
        original_slug = slug
        while Category.objects.filter(slug=slug).exists():
            slug = f"{original_slug}-{counter}"
            counter += 1
        
        Category.objects.create(
            name=name,
            slug=slug,
            description=description,
            is_active=is_active,
            image=image,
        )
        
        messages.success(request, 'Category added successfully!')
        return redirect('manage_categories')
    
    return render(request, 'admin_app/categories.html')


@admin_required
def edit_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    
    if request.method == 'POST':
        category.name = request.POST.get('name')
        category.description = request.POST.get('description', '')
        category.is_active = request.POST.get('is_active') == 'on'
        
        if 'image' in request.FILES:
            category.image = request.FILES['image']
        
        category.save()
        messages.success(request, 'Category updated successfully!')
        return redirect('manage_categories')
    
    context = {
        'category': category,
    }
    return render(request, 'admin_app/categories.html', context)


@admin_required
def delete_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    messages.success(request, 'Category deleted successfully!')
    return redirect('manage_categories')


# Order Management
@admin_required
def manage_orders(request):
    orders = Order.objects.all().select_related('user')
    
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    context = {
        'orders': orders,
        'current_status': status_filter,
    }
    return render(request, 'admin_app/orders.html', context)


@admin_required
def admin_order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    
    context = {
        'order': order,
    }
    return render(request, 'admin_app/order_detail.html', context)


@admin_required
def update_order_status(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        order.status = new_status
        
        if new_status == 'delivered':
            order.is_paid = True
        
        order.save()
        messages.success(request, f'Order status updated to {new_status}.')
    
    return redirect('admin_order_detail', order_number=order_number)


# User Management
@admin_required
def manage_users(request):
    users = User.objects.filter(profile__is_admin=False).select_related('profile')
    
    context = {
        'users': users,
    }
    return render(request, 'admin_app/users.html', context)


@admin_required
def user_detail(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user_orders = Order.objects.filter(user=user)[:10]
    
    context = {
        'user_obj': user,
        'user_orders': user_orders,
    }
    return render(request, 'admin_app/user_detail.html', context)


@admin_required
def toggle_user_status(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.is_active = not user.is_active
    user.save()
    
    status = 'activated' if user.is_active else 'deactivated'
    messages.success(request, f'User {user.username} has been {status}.')
    return redirect('manage_users')


# Message Management
@admin_required
def manage_messages(request):
    contact_messages = Contact.objects.all()
    
    context = {
        'contact_messages': contact_messages,
    }
    return render(request, 'admin_app/messages.html', context)


@admin_required
def view_message(request, message_id):
    message = get_object_or_404(Contact, id=message_id)
    message.is_read = True
    message.save()
    
    context = {
        'message': message,
    }
    return render(request, 'admin_app/messages.html', context)


@admin_required
def delete_message(request, message_id):
    message = get_object_or_404(Contact, id=message_id)
    message.delete()
    messages.success(request, 'Message deleted successfully!')
    return redirect('manage_messages')
