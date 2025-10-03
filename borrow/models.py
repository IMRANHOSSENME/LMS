from django.db import models

class Borrow(models.Model):
    member = models.ForeignKey('users.Member', on_delete=models.CASCADE)
    book = models.ForeignKey('books.Book', on_delete=models.CASCADE)
    borrow_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(blank=True, null=True)
    is_returned = models.BooleanField(default=False)
    STATUS_CHOICES = {
        'borrowed': 'Borrowed',
        'returned': 'Returned',
        'late': 'Late',
    }
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='borrowed')

    def __str__(self):
        return f"{self.member.username} borrowed {self.book.title}"
