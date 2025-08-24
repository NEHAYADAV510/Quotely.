from rest_framework import viewsets, permissions, generics, filters
from django.contrib.auth.models import User
from .models import Quote
from .serializers import QuoteSerializer, UserSerializer
from .permissions import IsOwnerOrReadOnly


class QuoteViewSet(viewsets.ModelViewSet):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['text', 'author', 'owner__username']
    ordering_fields = ['created_at', 'author']


    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]