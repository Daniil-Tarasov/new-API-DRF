from rest_framework.serializers import ModelSerializer, CharField, ValidationError

from users.models import User


class UserRegisterSerializer(ModelSerializer):
    password2 = CharField(write_only=True, label='Повтор пароля')

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'patronymic', 'password', 'password2')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise ValidationError('Пароли не совпадают')
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        email = validated_data.pop('email')
        first_name = validated_data.pop('first_name')
        last_name = validated_data.pop('last_name')
        patronymic = validated_data.get('patronymic', '')
        user = User.objects.create_user(
            email=email,
            first_name=first_name,
            last_name=last_name,
            patronymic=patronymic,
            password=password,
            **validated_data
        )
        return user
