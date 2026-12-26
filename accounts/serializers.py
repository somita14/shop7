import secrets

import attrs
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.models import CustomUser, OTP
from rest_framework_simplejwt.tokens import RefreshToken


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField(min_length=11)

    def validate_phone_number(self, value):
        if not value.isdigit():
            return serializers.ValidationError('phone number must be digits')
        if len(value) != 11:
            return serializers.ValidationError('invalid phone number')
        return value

    def create(self, validated_data):
        phone_number = validated_data['phone_number']
        user, created = CustomUser.objects.get_or_create(phone_number=phone_number, defaults={
            'username': phone_number,
        })

        OTP.objects.filter(
            user=user,
            is_used=False,
        ).update(is_used=True)

        code = f'{secrets.randbelow(100000):06d}'

        OTP.objects.create(
            user=user,
            code=code,
        )
        print(f'OTP code: {code}')
        return {
            'user': user,
            'message': 'your otp code send successfully',
        }


class VerifyOTPSerializer(serializers.Serializer):
    phone_number = serializers.CharField(min_length=11)
    code = serializers.CharField(min_length=6)

    def validate(self, attrs):
        phone_number = attrs['phone_number']
        code = attrs['code']

        try:
            user = CustomUser.objects.get(phone_number=phone_number)
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError('this phone number does not exist')

        otp = OTP.objects.filter(
            user=user,
        ).order_by('-created_at').first()

        if not otp:
            raise serializers.ValidationError('there is not otp phone this phone number.')

        if otp.is_used:
            raise serializers.ValidationError('this otp code is used before.')

        if otp.code != code:
            raise serializers.ValidationError('this otp code is not valid.')

        attrs['user'] = user
        attrs['otp'] = otp
        return attrs

    def create(self, validated_data):
        user = validated_data['user']
        otp = validated_data['otp']

        otp.is_used = True
        otp.save(update_fields=['is_used'])

        refresh = RefreshToken.for_user(user)
        access_token = refresh.access_token

        return {
            'user': user,
            'access_token': access_token,
            'refresh': str(refresh)
        }
