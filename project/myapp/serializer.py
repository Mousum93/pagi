from rest_framework import serializers
from myapp.models import *

class SchSerializer(serializers.ModelSerializer):
    class Meta:
        model=Sch
        fields='__all__'
class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model=Person
        fields='__all__'
    def to_representation(self, instance):
        resp = super().to_representation(instance)
        resp['sch'] = SchSerializer(instance.sch).data    
        return resp
    def validate_email(self,value):
        if Person.objects.filter(email=value).exists():
            raise serializers.ValidationError("email should be unique")
        return value 
    
    def validate_age(self,value):
        if age<=18:
            raise serializers.ValidationError("age should be more than 18+")
        return value