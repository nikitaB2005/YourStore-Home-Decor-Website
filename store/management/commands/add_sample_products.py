from django.core.management.base import BaseCommand
from store.models import Category, Product
from django.core.files import File
from django.utils.text import slugify
import os


class Command(BaseCommand):
    help = 'Add sample products with images'

    def handle(self, *args, **options):
        # Sample products data
        products_data = [
            # Living Room / Sofas
            {
                'name': 'Modern Green Velvet Sofa',
                'category': 'Sofas',
                'price': 52999,
                'discount_price': 45999,
                'description': 'Luxurious green velvet 3-seater sofa with gold legs. Perfect for modern living rooms.',
                'stock': 15,
                'image': 'sofa1.jpg',
                'is_featured': True
            },
            {
                'name': 'Minimalist Gray Sectional',
                'category': 'Sofas',
                'price': 79999,
                'discount_price': 67999,
                'description': 'Contemporary L-shaped sectional sofa in neutral gray. Fits perfectly in any living space.',
                'stock': 8,
                'image': 'sofa2.jpg',
                'is_featured': True
            },
            # Living Room
            {
                'name': 'Elegant Floor Lamp',
                'category': 'Living Room',
                'price': 6499,
                'discount_price': 4999,
                'description': 'Modern brass floor lamp with adjustable height. Adds warmth to any room.',
                'stock': 25,
                'image': 'lamp1.jpg',
                'is_featured': True
            },
            {
                'name': 'Wooden Coffee Table',
                'category': 'Living Room',
                'price': 15999,
                'discount_price': 12999,
                'description': 'Solid oak coffee table with minimalist design. Perfect centerpiece for your living room.',
                'stock': 12,
                'image': 'table1.jpg',
                'is_featured': False
            },
            # Plants
            {
                'name': 'Monstera Deliciosa',
                'category': 'Plants',
                'price': 1599,
                'discount_price': 1299,
                'description': 'Beautiful Swiss cheese plant in decorative ceramic pot. Air-purifying and easy to care for.',
                'stock': 30,
                'image': 'plant1.jpg',
                'is_featured': True
            },
            # Arts
            {
                'name': 'Abstract Canvas Art',
                'category': 'Arts',
                'price': 11999,
                'discount_price': 8999,
                'description': 'Large abstract painting on canvas. Hand-painted by local artists.',
                'stock': 5,
                'image': 'art1.jpg',
                'is_featured': True
            },
            # Handmade Decor
            {
                'name': 'Ceramic Vase Set',
                'category': 'Handmade Decor',
                'price': 4299,
                'discount_price': 3499,
                'description': 'Set of 3 handcrafted ceramic vases in earthy tones. Perfect for dried flowers.',
                'stock': 20,
                'image': 'vase1.jpg',
                'is_featured': False
            },
            # Hall
            {
                'name': 'Persian Style Rug',
                'category': 'Hall',
                'price': 19999,
                'discount_price': 15999,
                'description': 'Elegant Persian-style area rug. 200x300 cm. Soft and durable.',
                'stock': 10,
                'image': 'rug1.jpg',
                'is_featured': True
            },
            # Bedroom
            {
                'name': 'Velvet Cushion Set',
                'category': 'Bedroom',
                'price': 2999,
                'discount_price': 2499,
                'description': 'Set of 4 luxury velvet cushions in assorted colors. 45x45 cm each.',
                'stock': 40,
                'image': 'cushion1.jpg',
                'is_featured': True
            },
            # Additional products without images (will use placeholder)
            {
                'name': 'Dining Table Set',
                'category': 'Dining',
                'price': 42999,
                'discount_price': 35999,
                'description': '6-seater solid wood dining table with chairs. Rustic farmhouse style.',
                'stock': 6,
                'image': None,
                'is_featured': False
            },
            {
                'name': 'Kitchen Spice Rack',
                'category': 'Kitchen',
                'price': 2499,
                'discount_price': 1999,
                'description': 'Wall-mounted bamboo spice rack with 12 glass jars included.',
                'stock': 35,
                'image': None,
                'is_featured': False
            },
            {
                'name': 'Wall Clock Vintage',
                'category': 'Wall Decor',
                'price': 3499,
                'discount_price': 2999,
                'description': 'Vintage-style wall clock with Roman numerals. 40cm diameter.',
                'stock': 18,
                'image': None,
                'is_featured': False
            },
            {
                'name': 'Acrylic Paint Set',
                'category': 'Paints',
                'price': 1199,
                'discount_price': 899,
                'description': 'Professional grade acrylic paint set with 24 colors. Perfect for artists.',
                'stock': 50,
                'image': None,
                'is_featured': False
            },
        ]
        
        media_path = 'media/products/'
        
        for product_data in products_data:
            try:
                category = Category.objects.get(name=product_data['category'])
            except Category.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Category '{product_data['category']}' not found, skipping..."))
                continue
            
            # Check if product already exists
            if Product.objects.filter(name=product_data['name']).exists():
                self.stdout.write(self.style.WARNING(f"Product '{product_data['name']}' already exists, skipping..."))
                continue
            
            product = Product(
                name=product_data['name'],
                slug=slugify(product_data['name']),
                category=category,
                price=product_data['price'],
                discount_price=product_data['discount_price'],
                description=product_data['description'],
                stock=product_data['stock'],
                is_available=True,
                is_featured=product_data.get('is_featured', False)
            )
            
            # Add image if available
            if product_data['image']:
                image_path = os.path.join(media_path, product_data['image'])
                if os.path.exists(image_path):
                    with open(image_path, 'rb') as img_file:
                        product.image.save(product_data['image'], File(img_file), save=False)
            
            product.save()
            self.stdout.write(self.style.SUCCESS(f"Created product: {product_data['name']}"))
        
        self.stdout.write(self.style.SUCCESS(f"\nTotal products: {Product.objects.count()}"))
