from django.core.management.base import BaseCommand
from store.models import Category, Product
from django.core.files import File
from django.utils.text import slugify
import os


class Command(BaseCommand):
    help = 'Add Home Centre style products with images'

    def handle(self, *args, **options):
        # Home Centre style products - curated selection
        products_data = [
            # Wall Decor
            {
                'name': 'Ethnic Mandala Wall Art',
                'category': 'Wall Decor',
                'price': 2999,
                'discount_price': 1999,
                'description': 'Beautiful mandala design wall art with intricate patterns. Made from premium quality canvas with wooden frame. Size: 60x60 cm.',
                'stock': 25,
                'image': 'wall_art1.jpg',
                'is_featured': True
            },
            {
                'name': 'Decorative Round Mirror',
                'category': 'Wall Decor',
                'price': 4999,
                'discount_price': 3499,
                'description': 'Elegant sunburst design wall mirror with gold finish frame. Perfect for living room or hallway. Diameter: 80cm.',
                'stock': 15,
                'image': 'mirror1.jpg',
                'is_featured': True
            },
            {
                'name': 'Gallery Photo Frame Set',
                'category': 'Wall Decor',
                'price': 1999,
                'discount_price': 1499,
                'description': 'Set of 6 black wooden photo frames in various sizes. Create your own gallery wall. Includes hanging hardware.',
                'stock': 30,
                'image': 'frame1.jpg',
                'is_featured': False
            },
            {
                'name': 'Vintage Wall Clock',
                'category': 'Wall Decor',
                'price': 2499,
                'discount_price': 1799,
                'description': 'Retro style wall clock with Roman numerals. Antique brass finish. Silent quartz movement. Diameter: 40cm.',
                'stock': 20,
                'image': 'clock1.jpg',
                'is_featured': True
            },
            # Plants
            {
                'name': 'Artificial Fern in Ceramic Pot',
                'category': 'Plants',
                'price': 1299,
                'discount_price': 899,
                'description': 'Lifelike artificial fern plant in glazed ceramic pot. No maintenance required. Height: 45cm.',
                'stock': 40,
                'image': 'planter1.jpg',
                'is_featured': False
            },
            # Handmade Decor
            {
                'name': 'Decorative Wooden Bowl Set',
                'category': 'Handmade Decor',
                'price': 1799,
                'discount_price': 1299,
                'description': 'Set of 3 hand-carved wooden bowls in natural finish. Perfect for serving or display. Various sizes.',
                'stock': 25,
                'image': 'bowl1.jpg',
                'is_featured': False
            },
            {
                'name': 'Brass Buddha Statue',
                'category': 'Handmade Decor',
                'price': 3999,
                'discount_price': 2999,
                'description': 'Handcrafted brass Buddha statue in meditation pose. Antique finish. Height: 25cm. Perfect for home altar or decor.',
                'stock': 10,
                'image': 'statue1.jpg',
                'is_featured': True
            },
            {
                'name': 'Woven Storage Basket Set',
                'category': 'Handmade Decor',
                'price': 1599,
                'discount_price': 1199,
                'description': 'Set of 3 hand-woven seagrass baskets with handles. Great for storage and organization. Natural color.',
                'stock': 35,
                'image': 'basket1.jpg',
                'is_featured': False
            },
            # Living Room
            {
                'name': 'Knitted Throw Blanket',
                'category': 'Living Room',
                'price': 2499,
                'discount_price': 1899,
                'description': 'Soft chunky knit throw blanket in cream color. 100% acrylic. Size: 130x170 cm. Machine washable.',
                'stock': 30,
                'image': 'throw1.jpg',
                'is_featured': True
            },
            {
                'name': 'Marble Serving Tray',
                'category': 'Living Room',
                'price': 1999,
                'discount_price': 1499,
                'description': 'Elegant white marble tray with brass handles. Perfect for serving or as decorative accessory. Size: 40x25 cm.',
                'stock': 20,
                'image': 'tray1.jpg',
                'is_featured': False
            },
            {
                'name': 'Aromatherapy Reed Diffuser',
                'category': 'Living Room',
                'price': 899,
                'discount_price': 699,
                'description': 'Lavender scented reed diffuser in glass bottle. Long-lasting fragrance for up to 90 days. 100ml.',
                'stock': 50,
                'image': 'diffuser1.jpg',
                'is_featured': False
            },
            # Dining
            {
                'name': 'Ceramic Dinner Set 18 Pcs',
                'category': 'Dining',
                'price': 4999,
                'discount_price': 3999,
                'description': 'Complete dinner set for 6 people. Includes 6 dinner plates, 6 side plates, 6 bowls. White with gold rim.',
                'stock': 12,
                'image': None,
                'is_featured': True
            },
            {
                'name': 'Cotton Table Runner',
                'category': 'Dining',
                'price': 799,
                'discount_price': 599,
                'description': 'Hand-block printed cotton table runner in indigo blue. Size: 35x180 cm. Machine washable.',
                'stock': 40,
                'image': None,
                'is_featured': False
            },
            # Kitchen
            {
                'name': 'Copper Canister Set',
                'category': 'Kitchen',
                'price': 2499,
                'discount_price': 1899,
                'description': 'Set of 4 copper-finish stainless steel canisters for tea, coffee, sugar, and snacks. Airtight lids.',
                'stock': 25,
                'image': None,
                'is_featured': False
            },
            {
                'name': 'Wooden Cutting Board Set',
                'category': 'Kitchen',
                'price': 1499,
                'discount_price': 1099,
                'description': 'Set of 3 acacia wood cutting boards in different sizes. Food safe oil finish. Juice groove design.',
                'stock': 30,
                'image': None,
                'is_featured': False
            },
            # Bedroom
            {
                'name': 'Silk Cushion Covers Set',
                'category': 'Bedroom',
                'price': 1999,
                'discount_price': 1499,
                'description': 'Set of 5 silk cushion covers with traditional brocade work. Gold and maroon color. Size: 40x40 cm.',
                'stock': 20,
                'image': None,
                'is_featured': True
            },
            {
                'name': 'Ceramic Bedside Lamp',
                'category': 'Bedroom',
                'price': 2999,
                'discount_price': 2299,
                'description': 'Contemporary ceramic table lamp with linen shade. Soft warm light. Height: 45cm. LED compatible.',
                'stock': 18,
                'image': None,
                'is_featured': False
            },
            # Arts
            {
                'name': 'Rajasthani Miniature Painting',
                'category': 'Arts',
                'price': 5999,
                'discount_price': 4499,
                'description': 'Authentic Rajasthani miniature painting on silk. Traditional Mughal style art. Framed. Size: 30x40 cm.',
                'stock': 8,
                'image': None,
                'is_featured': True
            },
            {
                'name': 'Metal Wall Sculpture',
                'category': 'Arts',
                'price': 7999,
                'discount_price': 5999,
                'description': 'Abstract metal wall sculpture in bronze finish. 3D effect. Contemporary design. Size: 90x60 cm.',
                'stock': 5,
                'image': None,
                'is_featured': False
            },
            # Hall
            {
                'name': 'Jute Area Rug',
                'category': 'Hall',
                'price': 3999,
                'discount_price': 2999,
                'description': 'Natural jute area rug with braided pattern. Eco-friendly and durable. Size: 150x210 cm.',
                'stock': 15,
                'image': None,
                'is_featured': False
            },
            {
                'name': 'Console Table with Drawer',
                'category': 'Hall',
                'price': 12999,
                'discount_price': 9999,
                'description': 'Sheesham wood console table with 2 drawers and shelf. Perfect for entryway. Size: 120x35x80 cm.',
                'stock': 8,
                'image': None,
                'is_featured': True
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
            
            # Generate unique slug
            base_slug = slugify(product_data['name'])
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            product = Product(
                name=product_data['name'],
                slug=slug,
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
            self.stdout.write(self.style.SUCCESS(f"Created: {product_data['name']}"))
        
        self.stdout.write(self.style.SUCCESS(f"\n✅ Total products in store: {Product.objects.count()}"))
