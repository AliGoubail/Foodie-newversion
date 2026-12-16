import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from menu.models import Category, MenuItem

print("🌱 Seeding Ebla3 database...")

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@ebla3.com', 'admin123')
    print("✅ Admin created: admin / admin123")

data = {
    ('Shawarma', 'shawrma'): [
        ('Beef Shawarma',    'Juicy marinated beef wrapped in warm pita bread with tahini sauce.',    12.99, 'https://images.unsplash.com/photo-1561651823-34feb02250e4?w=600'),
        ('Chicken Shawarma', 'Tender grilled chicken with garlic sauce and pickles in fresh bread.',  10.99, 'https://images.unsplash.com/photo-1529006557810-274b9b2fc783?w=600'),
    ],
    ('Pizza', 'pizza'): [
        ('Margherita Pizza',  'Classic pizza with San Marzano tomatoes, fresh mozzarella, and basil.', 15.99, 'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=600'),
        ('Pepperoni Pizza',   'Loaded with spicy pepperoni, mozzarella, and rich tomato sauce.',       17.99, 'https://images.unsplash.com/photo-1628840042765-356cda07504e?w=600'),
        ('BBQ Chicken Pizza', 'Smoky BBQ sauce, grilled chicken, red onion, and cheddar.',             18.99, 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=600'),
    ],
    ('Burgers', 'burgers'): [
        ('Triple Beef Burger',    'Triple beef patty with fresh tomatoes, ketchup and lettuce.',       18.99, 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600'),
        ('Triple Chicken Burger', 'Triple chicken patty with fresh tomatoes, ketchup and lettuce.',    17.99, 'https://images.unsplash.com/photo-1550547660-d9450f859349?w=600'),
        ('Veggie Burger',         'Plant-based patty with avocado, lettuce and tomato.',               14.99, 'https://images.unsplash.com/photo-1520072959219-c595dc870360?w=600'),
    ],
    ('Pasta', 'pasta'): [
        ('White Pasta',     'Creamy Alfredo pasta with parmesan and fresh herbs.',                     15.99, 'https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9?w=600'),
        ('Bolognese Pasta', 'Rich meat sauce with slow-cooked tomatoes over penne.',                   16.99, 'https://images.unsplash.com/photo-1555949258-eb67b1ef0ceb?w=600'),
    ],
    ('Grills', 'grills'): [
        ('Kabab',       'Marinated meat skewers with fresh vegetables and garlic sauce.',              12.99, 'https://images.unsplash.com/photo-1544025162-d76694265947?w=600'),
        ('Mixed Grill', 'A feast of grilled meats: kabab, shish tawook and kofta.',                   24.99, 'https://images.unsplash.com/photo-1529692236671-f1f6cf9683ba?w=600'),
    ],
}

for (cat_name, cat_slug), items in data.items():
    cat, _ = Category.objects.get_or_create(name=cat_name, defaults={'slug': cat_slug})
    for name, desc, price, img_url in items:
        MenuItem.objects.get_or_create(name=name, defaults={
            'category': cat, 'description': desc,
            'price': price, 'image_url': img_url,
        })
    print(f"  ✅ {cat_name} — {len(items)} items")

print("\n🎉 Done!")
print("   Admin: http://127.0.0.1:8000/admin  →  admin / admin123")
