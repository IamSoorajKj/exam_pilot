from rest_framework import serializers
from accounts.models import User,TrainerProfile,StudentProfile

class TrainerSerializer(serializers.ModelSerializer):
  class Meta:
    model=User
    fields=['id','username','password','email','phone','role']
    read_only_fields=['id','role']

  def create(self,validated_data):
    return User.objects.create_user(**validated_data,role='trainer')


class TrainerProfileSerializer(serializers.ModelSerializer):
  class Meta:
    model=TrainerProfile
    fields="__all__"
    read_only_fields=['id','user','created_at','updated_at']


class StudentSerializer(serializers.ModelSerializer):
  class Meta:
    model=User
    fields=['id','username','password','email','phone','role']
    read_only_fields=['id','role']

  def create(self,validated_data):
    return User.objects.create_user(**validated_data,role='student')
    

class StudentProfileSerializer(serializers.ModelSerializer):
  class Meta:
    model=StudentProfile
    fields="__all__"
    read_only_fields=['id','user','created_at','updated_at']