import random

# sample fake book titles
book_titles = [
    "Whispers in the Dark", "Shadows of Tomorrow", "Journey to the Unknown",
    "Beyond the Horizon", "The Hidden Garden", "Echoes of Silence",
    "Dreams of Tomorrow", "Storms and Sunshine", "The Forgotten Path",
    "Voices in the Wind"
]


ratings = ["One", "Two", "Three", "Four", "Five"]


products = [
    {
        "name": random.choice(book_titles),
        "price": f"£{random.uniform(5, 50):.2f}",
        "rating": random.choice(ratings)
    }
    for _ in range(20)
]


n = int(input("Enter number of products to fetch: "))

print("\nProduct Details:\n")
for i, product in enumerate(products[:n], start=1):
    print(f"{i}. Name: {product['name']}")
    print(f"   Price: {product['price']}")
    print(f"   Rating: {product['rating']}\n")
