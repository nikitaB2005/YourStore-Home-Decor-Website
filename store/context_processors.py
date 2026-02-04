from .models import Category, Cart


def categories_processor(request):
    categories = Category.objects.filter(is_active=True)
    return {'categories': categories}


def cart_count_processor(request):
    cart_count = 0
    if request.user.is_authenticated:
        cart_count = Cart.objects.filter(user=request.user).count()
    return {'cart_count': cart_count}
