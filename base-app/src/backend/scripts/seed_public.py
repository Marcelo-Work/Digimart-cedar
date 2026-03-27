from api.models import User, Product, Cart

customer = User.objects.create_user(
    email='customer@public.com',
    username='customer_public',
    password='PublicPass123!',
    first_name='John',
    last_name='Doe',
    role='customer'
)

vendor = User.objects.create_user(
    email='vendor@public.com',
    username='vendor_public',
    password='PublicPass123!',
    first_name='Jane',
    last_name='Smith',
    role='vendor'
)

admin = User.objects.create_user(
    email='admin@public.com',
    username='admin_public',
    password='PublicPass123!',
    first_name='Admin',
    last_name='User',
    role='admin'
)

products_data = [
    {'title': 'Software License A', 'price': '29.99', 'description': 'Premium software license'},
    {'title': 'Ebook Bundle B', 'price': '19.99', 'description': 'Collection of ebooks'},
    {'title': 'Design Asset C', 'price': '49.99', 'description': 'Professional design templates'},
    {'title': 'Course Access D', 'price': '99.99', 'description': 'Online course subscription'},
    {'title': 'Plugin Pack E', 'price': '39.99', 'description': 'Developer plugins'},
    {'title': 'Stock Photos F', 'price': '24.99', 'description': 'High resolution images'},
    {'title': 'Font Collection G', 'price': '34.99', 'description': 'Premium fonts'},
    {'title': 'Video Template H', 'price': '59.99', 'description': 'Video editing templates'},
    {'title': 'Music Pack I', 'price': '44.99', 'description': 'Royalty free music'},
    {'title': 'Icon Set J', 'price': '14.99', 'description': 'UI icon collection'},
]

for prod in products_data:
    Product.objects.create(
        title=prod['title'],
        description=prod['description'],
        price=prod['price'],
        file_url=f'/downloads/{prod["title"].lower().replace(" ", "-")}',
        vendor=vendor
    )

Cart.objects.create(user=customer, items=[])

print("✅ Public seed completed!")