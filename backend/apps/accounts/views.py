from smtplib import SMTPException

from django.contrib.auth import get_user_model
from django.core.mail import BadHeaderError
from django.db import IntegrityError, transaction
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from rest_framework_simplejwt.views import TokenObtainPairView

from apps.accounts.serializers import RegistrationSerializer, UserSerializer
from apps.accounts.services.email_verification import (
    VerificationRateLimited,
    issue_email_verification_code,
    verify_email_code,
)

User = get_user_model()


class EmailOrUsernameTokenSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        identifier = attrs.get(User.USERNAME_FIELD)
        if isinstance(identifier, str) and "@" in identifier:
            user = User.objects.filter(email__iexact=identifier).only("username").first()
            attrs[User.USERNAME_FIELD] = user.get_username() if user else identifier
        return super().validate(attrs)


class EmailOrUsernameTokenView(TokenObtainPairView):
    serializer_class = EmailOrUsernameTokenSerializer


class RegistrationView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = (AllowAny,)

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            user = serializer.save(is_active=False)
            issue_email_verification_code(user)
        except (BadHeaderError, OSError, SMTPException):
            return Response(
                {"detail": "ارسال ایمیل تأیید ممکن نشد. تنظیمات ایمیل سرور را بررسی کنید.", "code": "email_delivery_failed"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        except IntegrityError:
            return Response(
                {"detail": "ثبت‌نام با این مشخصات ممکن نیست."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(
            {
                "detail": "حساب ایجاد شد. کد تأیید به ایمیل شما ارسال شد.",
                "email": user.email,
                "verification_required": True,
            },
            status=status.HTTP_201_CREATED,
        )


class VerifyEmailView(APIView):
    permission_classes = (AllowAny,)

    def post(self, request):
        email = str(request.data.get("email", "")).strip().lower()
        code = str(request.data.get("code", "")).strip()
        if not email or len(code) != 6 or not code.isdigit():
            return Response(
                {"detail": "ایمیل و کد شش‌رقمی معتبر الزامی است."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user = User.objects.filter(email__iexact=email, is_active=False).first()
        if user is None or not verify_email_code(user, code):
            return Response(
                {"detail": "کد تأیید نامعتبر، منقضی یا بیش از حد تلاش شده است."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response({"detail": "ایمیل با موفقیت تأیید شد. اکنون می‌توانید وارد شوید."})


class ResendVerificationView(APIView):
    permission_classes = (AllowAny,)

    def post(self, request):
        email = str(request.data.get("email", "")).strip().lower()
        user = User.objects.filter(email__iexact=email, is_active=False).first()
        if user is None:
            return Response({"detail": "اگر حساب تأییدنشده‌ای با این ایمیل وجود داشته باشد، کد ارسال می‌شود."})
        try:
            issue_email_verification_code(user)
        except VerificationRateLimited:
            return Response({"detail": "در صورت معتبر بودن حساب، کد جدید ارسال خواهد شد."})
        except (BadHeaderError, OSError, SMTPException):
            return Response(
                {"detail": "ارسال ایمیل ممکن نشد. تنظیمات ایمیل سرور را بررسی کنید."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response({"detail": "در صورت معتبر بودن حساب، کد جدید ارسال شد."})


class LogoutView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response(
                {"detail": "توکن نوسازی الزامی است."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            token = RefreshToken(refresh_token)
            if str(token.get("user_id")) != str(request.user.pk):
                return Response(
                    {"detail": "این توکن به حساب کاربری فعلی تعلق ندارد."},
                    status=status.HTTP_403_FORBIDDEN,
                )
            token.blacklist()
        except TokenError:
            return Response(
                {"detail": "توکن نوسازی معتبر نیست یا قبلاً باطل شده است."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(status=status.HTTP_205_RESET_CONTENT)


class CurrentUserView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticated,)

    def get_object(self):
        return self.request.user
