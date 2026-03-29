import os
import sys
import django

# Setup Django environment
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from api.models import User, Product, Cart

def seed_data():
    print("🌱 Starting public data seeding...")

    # ==============================================================================
    # 1. CREATE USER (Safe: Won't crash if exists)
    # ==============================================================================
    username = "customer_public"
    email = "customer@public.com"
    password = "PublicPass123!"
    
    user, created = User.objects.get_or_create(
        username=username,
        defaults={
            'email': email,
            'is_active': True
        }
    )
    
    if created:
        user.set_password(password)
        if hasattr(user, 'role'):
            user.role = 'customer'
        user.save()
        print(f"✅ Created user: {username}")
    else:
        print(f"⏭️  User {username} already exists.")

    # Ensure password is set correctly even if user existed (fixes login issues)
    # Note: In a real scenario, we wouldn't reset existing passwords, 
    # but for seeding/demo purposes, this ensures the demo credentials always work.
    user.set_password(password)
    if hasattr(user, 'role') and not user.role:
        user.role = 'customer'
    user.save()

    # ==============================================================================
    # 2. CREATE PRODUCTS (Safe: Won't crash if exists)
    # ==============================================================================
    products_data = [
        {
            "title": "Premium Wireless Headphones",
            "price": "199.99",
            "description": "High-quality noise-canceling headphones with 30h battery life."
        },
        {
            "title": "Mechanical Gaming Keyboard",
            "price": "89.50",
            "description": "RGB backlit mechanical keyboard with blue switches."
        },
        {
            "title": "4K Ultra HD Monitor",
            "price": "349.00",
            "description": "27-inch IPS panel with 144Hz refresh rate."
        },
        {
            "title": "Ergonomic Office Chair",
            "price": "249.00",
            "description": "Lumbar support and adjustable height for maximum comfort."
        },
        {
            "title": "USB-C Hub Adapter",
            "price": "45.99",
            "description": "7-in-1 hub with HDMI, USB 3.0, and SD card reader."
        }
    ]

    created_count = 0
    for p_data in products_data:
        obj, created = Product.objects.get_or_create(
            title=p_data["title"],
            defaults={
                "price": p_data["price"],
                "description": p_data["description"],
                "vendor": user,
                "file_url": "https://via.placeholder.com/300?text=" + p_data["title"].replace(" ", "+")
            }
        )
        if created:
            created_count += 1
            print(f"➕ Created product: {p_data['title']}")
        else:
            print(f"⏭️  Product exists: {p_data['title']}")

    # ==============================================================================
    # 3. CREATE EMPTY CART FOR USER
    # ==============================================================================
    cart, _ = Cart.objects.get_or_create(user=user)
    print(f"🛒 Cart ensured for {username}")

    print("\n" + "="*50)
    print(f"✅ Public seed completed!")
    print(f"   - Users: {User.objects.count()}")
    print(f"   - Products: {Product.objects.count()}")
    print(f"   - Login with: {email} / {password}")
    print("="*50)

if __name__ == "__main__":
    seed_data()