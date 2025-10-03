from borrow.models import Borrow
from rest_framework import serializers

class BorrowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Borrow
        fields = ('book', 'member', 'borrow_date', 'return_date','status')
        read_only_fields = ('id',)
