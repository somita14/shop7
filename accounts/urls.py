from rest_framework.routers import DefaultRouter

from accounts.views import LoginViewSet, VerifyOTPViewSet

router = DefaultRouter()

router.register(r'login', LoginViewSet, basename='login')
router.register(r'verify-otp', VerifyOTPViewSet, basename='verify_otp')
urlpatterns = router.urls
