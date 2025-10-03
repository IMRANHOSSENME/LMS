from django.shortcuts import render , redirect ,HttpResponse
from rest_framework.views import APIView as DRFAPIView

class APIView(DRFAPIView):
    def get(self, request):
        return HttpResponse("Hello, this is the API view.")

    def post(self, request):
        # Handle POST request
        return HttpResponse("POST request received.")