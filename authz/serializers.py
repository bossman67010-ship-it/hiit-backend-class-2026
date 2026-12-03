from rest_framework import serializers
from user.models import STATES, GENDER, User, TYPE


class SignupSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    password = serializers.CharField(min_length=5, max_length=50, write_only=True)
    phone = serializers.CharField(min_length=14, max_length=14)
    state_of_origin = serializers.ChoiceField(choices=[x[0] for x in STATES])
    gender = serializers.ChoiceField(choices=[x[0] for x in GENDER])
    type = serializers.ChoiceField(choices=[x[0] for x in TYPE])
    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "phone","state_of_origin", 
                  "password", "gender", "type", "created_at"]


    def validate(self, attrs):
        email = attrs.get("email").lower()
        first_name = attrs.get("first_name")
        last_name = attrs.get("last_name")
        phone = attrs.get("phone")
        if not first_name.isalpha():
            raise serializers.ValidationError("first name must contain only alphabets")
        if not last_name.isalpha():
            raise serializers.ValidationError("last name must contain only alphabets")
        if not phone.startswith("+234"):
            raise serializers.ValidationError("Phone number must start with +234")
        attrs["email"] = email
        return attrs

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()
