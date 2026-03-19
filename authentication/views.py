from rest_framework import generics, status
from rest_framework.response import Response
from django.contrib.auth.hashers import check_password
from .models import Signup
from .serializer import SignupSerializer, LoginSerializer


# ✅ Signup View
class SignupView(generics.CreateAPIView):
    queryset = Signup.objects.all()
    serializer_class = SignupSerializer


# ✅ Login View
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get("email")
        password = serializer.validated_data.get("password")

        try:
            user = Signup.objects.get(email=email)
        except Signup.DoesNotExist:
            return Response({"error": "Invalid email or password"}, status=status.HTTP_400_BAD_REQUEST)

        if not check_password(password, user.password):
            return Response({"error": "Invalid email or password"}, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {
                "message": "Login successful",
                "full_name": user.full_name,
                "email": user.email
            },
            status=status.HTTP_200_OK,
        )
