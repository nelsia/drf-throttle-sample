from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView


from oauth2_provider.contrib.rest_framework.authentication import OAuth2Authentication
from oauth2_provider.contrib.rest_framework.permissions import TokenHasScope


class NoAuthThrottleView(APIView):
    throttle_classes = [AnonRateThrottle] # Rate Limit
    
    def get(self, request, *args, **kwargs):
        return Response({"message": "This is a throttled view."})


class AuthThrottleView(APIView):
    authentication_classes = [OAuth2Authentication]  # Require OAuth2Authentication
    permission_classes = [TokenHasScope]  # Require authentication
    required_scopes = ['read']  # Required scopes
    throttle_classes = [AnonRateThrottle] # Rate Limit
    
    def get(self, request, *args, **kwargs):
        return Response({"message": "This is a throttled view."})
