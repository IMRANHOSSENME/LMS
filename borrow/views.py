from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework import status , mixins , generics
from rest_framework.response import Response
from borrow.models import Borrow
from books.models import Book
from users.models import Member
from borrow.serializers import BorrowSerializer
from rest_framework import viewsets

class BorrowViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Borrow.objects.all()
    serializer_class = BorrowSerializer

@api_view(['POST', 'GET']) 
def borrow_book(request, book_id):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
    try:
        member = Member.objects.get(user=request.user)
    except Member.DoesNotExist:
        return Response({'error': 'Member profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    try:
        book = Book.objects.get(id=book_id)
    except Book.DoesNotExist:
        return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        return Response({
            'book_id': book.id,
            'title': book.title,
            'author': book.author,
            'available_copies': book.available_copies,
            'can_borrow': book.available_copies > 0,
            'already_borrowed': Borrow.objects.filter(user=member, book=book, return_date__isnull=True).exists()
        })
    
    if book.available_copies < 1:
        return Response({'error': 'No available copies'}, status=status.HTTP_400_BAD_REQUEST)

    existing_borrow = Borrow.objects.filter(user=member, book=book, return_date__isnull=True).exists()
    if existing_borrow:
        return Response({'error': 'You have already borrowed this book'}, status=status.HTTP_400_BAD_REQUEST)

    borrow = Borrow.objects.create(user=member, book=book, borrow_date=timezone.now())
    book.available_copies -= 1
    book.save()
    
    serializer = BorrowSerializer(borrow)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['POST', 'GET'])
def return_book(request, borrow_id):
    if not request.user.is_authenticated:
        return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
    try:
        member = Member.objects.get(user=request.user)
    except Member.DoesNotExist:
        return Response({'error': 'Member profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    try:
        borrow = Borrow.objects.get(id=borrow_id, user=member, return_date__isnull=True)
    except Borrow.DoesNotExist:
        return Response({'error': 'Borrow record not found or already returned'}, status=status.HTTP_404_NOT_FOUND)
    

    if request.method == 'GET':
        serializer = BorrowSerializer(borrow)
        return Response({
            'borrow_record': serializer.data,
            'can_return': True,
            'book_title': borrow.book.title
        })
    

    borrow.return_date = timezone.now()
    borrow.save()
    
    book = borrow.book
    book.available_copies += 1
    book.save()
    
    serializer = BorrowSerializer(borrow)
    return Response(serializer.data, status=status.HTTP_200_OK)
