from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Test
from .serslizers import TestSeralizer

class TestApiView(ListCreateAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSeralizer

class TestDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Test.objects.all()
    serializer_class = TestSeralizer