from django.core.management.base import BaseCommand
from django.db import transaction
from django.contrib.auth.models import User as DjangoUser
from faker import Faker
import random
from datetime import timedelta

from datetime import timezone
from datetime import timezone as dt_timezone

from users.models import User, Member
from books.models import Author, Category, Book
from borrow.models import Borrow

fake = Faker()

class Command(BaseCommand):
    help = "Seed Users, Members, Authors, Categories, Books, Borrow Records"

    @transaction.atomic
    def handle(self, *args, **kwargs):
        NUM_USERS = 30
        NUM_MEMBERS = 20
        NUM_AUTHORS = 10
        NUM_CATEGORIES = 8
        NUM_BOOKS = 50
        NUM_BORROWS = 40

        self.stdout.write("Seeding started...")

        # --- Users ---
        users = []
        for _ in range(NUM_USERS):
            user = User.objects.create(
                username=fake.user_name() + str(random.randint(1,999)),
                email=fake.email(),
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                number=fake.phone_number()[:15]
            )
            users.append(user)
        self.stdout.write(f"Created {len(users)} users")

        # --- Members ---
        members = []
        for user in random.sample(users, NUM_MEMBERS):
            member = Member.objects.create(user=user)
            members.append(member)
        self.stdout.write(f"Created {len(members)} members")

        # --- Authors ---
        authors = []
        for _ in range(NUM_AUTHORS):
            author = Author.objects.create(
                name=fake.name(),
                bio=fake.text(max_nb_chars=200)
            )
            authors.append(author)
        self.stdout.write(f"Created {len(authors)} authors")

        # --- Categories ---
        sample_categories = ["Fantasy","Sci-Fi","History","Programming","Romance","Mystery","Poetry","Biography"]
        categories = []
        for name in sample_categories[:NUM_CATEGORIES]:
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={"description": fake.text(max_nb_chars=100)}
            )
            categories.append(category)
        self.stdout.write(f"Created {len(categories)} categories")

        # --- Books ---
        books = []
        for _ in range(NUM_BOOKS):
            total_copies = random.randint(1,10)
            available_copies = random.randint(0, total_copies)
            book = Book.objects.create(
                title=fake.sentence(nb_words=4),
                author=random.choice(authors),
                category=random.choice(categories),
                isbn=fake.isbn13().replace("-", "")[:13],
                published_date=fake.date_this_decade(),
                available_copies=available_copies,
                description=fake.text(max_nb_chars=200)
            )
            books.append(book)
        self.stdout.write(f"Created {len(books)} books")

        # --- Borrow Records ---
        borrows_created = 0
        for _ in range(NUM_BORROWS):
            available_books = [bk for bk in books if bk.available_copies > 0]
            if not available_books or not members:
                break
            book = random.choice(available_books)
            member = random.choice(members)

            borrow_date = fake.date_time_between(start_date='-90d', end_date='now', tzinfo=timezone.utc)
            return_date = borrow_date + timedelta(days=random.randint(7,30))

            borrow = Borrow.objects.create(
                book=book,
                member=member,
                borrow_date=borrow_date,
                return_date=return_date,
                is_returned=random.choice([True, False]),
                status=random.choice(['borrowed','returned','overdue'])
            )

            # update available copies
            if not borrow.is_returned:
                book.available_copies = max(0, book.available_copies - 1)
                book.save()

            borrows_created += 1

        self.stdout.write(f"Created {borrows_created} borrow records")
        self.stdout.write("Seeding finished!")