from django.core.management.base import BaseCommand
from faker import Faker
import random
from books.models import Author, Book, Category
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'your_project.settings')
django.setup()


fake = Faker()

class Command(BaseCommand):
    help = "Generate 50 dummy books with authors and categories"

    def handle(self, *args, **kwargs):
        # Create categories
        category_names = ["Fantasy", "Sci-Fi", "History", "Programming", "Romance"]
        categories = []
        for name in category_names:
            category, _ = Category.objects.get_or_create(
                name=name,
                defaults={"description": fake.text(max_nb_chars=100)}
            )
            categories.append(category)

        # Create 10 authors
        authors = []
        for _ in range(10):
            author = Author.objects.create(
                name=fake.name(),
                bio=fake.text(max_nb_chars=200),
                birth_date=fake.date_of_birth(minimum_age=25, maximum_age=80)
            )
            authors.append(author)

        # Create 50 books
        for _ in range(50):
            book = Book.objects.create(
                title=fake.sentence(nb_words=4),
                author=random.choice(authors),
                isbn=fake.isbn13(),
                category=random.choice(categories),
                published_date=fake.date_between(start_date='-10y', end_date='today'),
                available_copies=random.randint(1, 10),
                description=fake.text(max_nb_chars=300)
            )
            self.stdout.write(self.style.SUCCESS(f"Added book: {book.title}"))