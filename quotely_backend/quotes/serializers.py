from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Quote

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'email')  # 👈 add email

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data.get('email', '')
        )
        user.set_password(validated_data['password'])
        user.save()
        return user


class QuoteSerializer(serializers.ModelSerializer):
    owner_username = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Quote
        fields = ('id', 'text', 'author', 'owner_username', 'created_at', 'updated_at')
        read_only_fields = ('owner_username', 'created_at', 'updated_at') 