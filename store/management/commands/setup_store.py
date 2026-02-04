from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from store.models import Category, UserProfile


class Command(BaseCommand):
    help = 'Setup initial data for YourStore'

    def handle(self, *args, **options):
        # Create categories
        categories_data = [
            {'name': 'Living Room', 'slug': 'living-room', 'description': 'Beautiful decor items for your living room'},
            {'name': 'Dining', 'slug': 'dining', 'description': 'Elegant dining room decorations'},
            {'name': 'Kitchen', 'slug': 'kitchen', 'description': 'Stylish kitchen accessories and decor'},
            {'name': 'Bedroom', 'slug': 'bedroom', 'description': 'Cozy bedroom decor and accessories'},
            {'name': 'Handmade Decor', 'slug': 'handmade-decor', 'description': 'Unique handcrafted decoration items'},
            {'name': 'Hall', 'slug': 'hall', 'description': 'Welcoming hallway decorations'},
            {'name': 'Sofas', 'slug': 'sofas', 'description': 'Comfortable and stylish sofas'},
            {'name': 'Wall Decor', 'slug': 'wall-decor', 'description': 'Beautiful wall decorations and art'},
            {'name': 'Paints', 'slug': 'paints', 'description': 'Artistic paintings and wall art'},
            {'name': 'Plants', 'slug': 'plants', 'description': 'Indoor plants and planters'},
            {'name': 'Arts', 'slug': 'arts', 'description': 'Artistic pieces and sculptures'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={
                    'name': cat_data['name'],
                    'description': cat_data['description'],
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {cat_data["name"]}'))
            else:
                self.stdout.write(f'Category already exists: {cat_data["name"]}')

        # Create admin user
        admin_username = 'admin'
        admin_email = 'admin@yourstore.com'
        admin_password = 'admin123'

        if not User.objects.filter(username=admin_username).exists():
            admin_user = User.objects.create_superuser(
                username=admin_username,
                email=admin_email,
                password=admin_password,
                first_name='Admin',
                last_name='User'
            )
            UserProfile.objects.create(
                user=admin_user,
                is_admin=True
            )
            self.stdout.write(self.style.SUCCESS(f'Created admin user: {admin_username}'))
            self.stdout.write(self.style.WARNING(f'Admin password: {admin_password}'))
        else:
            self.stdout.write(f'Admin user already exists: {admin_username}')

        self.stdout.write(self.style.SUCCESS('\nSetup completed successfully!'))
        self.stdout.write(self.style.SUCCESS('You can now login to admin panel at /admin-panel/login/'))
