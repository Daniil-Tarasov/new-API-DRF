import jwt
from django.contrib.auth.models import AnonymousUser
from django.conf import settings
from .models import User, BlacklistedToken
from django.utils.deprecation import MiddlewareMixin


class CustomAuthMiddleware(MiddlewareMixin):
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION')
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]

            if BlacklistedToken.objects.filter(token=token).exists():
                request.user = AnonymousUser()
            else:
                try:
                    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
                    user_id = payload['user_id']

                    user = User.objects.get(id=user_id)
                    if user.is_active:
                        request.user = user
                    else:
                        request.user = AnonymousUser()
                except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
                    request.user = AnonymousUser()
        else:
            request.user = AnonymousUser()

        response = self.get_response(request)
        return response
