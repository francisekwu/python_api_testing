from rest_framework import serializers
from .models import post    

class postSerializer(serializers.ModelSerializer):
    class Meta:
        model=post
        fields=['id','title','content','created_at','updated_at']
        ref_name = 'V1Post'
        