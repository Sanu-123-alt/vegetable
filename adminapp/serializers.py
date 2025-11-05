from rest_framework import serializers
from . models import*

# if model is not defined in models.py then use,
# class vegetablesSerilizers(serializers.Serializer):
#     name=serializers.CharField(max_length=100)
#     weight=serializers.IntegerField()
#     price=serializers.IntegerField()
#     image=serializers.ImageField(upload_to="images")

class vegetablesModelSerilizers(serializers.ModelSerializer):
 class Meta:
       model = vegetables
       fields ='__all__'