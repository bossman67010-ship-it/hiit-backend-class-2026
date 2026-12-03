from rest_framework import serializers

class BujuSerializer(serializers.Serializer):
    age = serializers.IntegerField()
    address = serializers.CharField()

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Age must be 18 and above")
        if value > 80:
            raise serializers.ValidationError("Age can not be above 80")
        return value