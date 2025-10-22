from django.urls import path, include

from .views import NoAuthThrottleView, AuthThrottleView


urlpatterns = [
    path("throttle/auth/", AuthThrottleView.as_view(), name="auth"),
    path("throttle/noauth/", NoAuthThrottleView.as_view(), name="noauth"),
]
