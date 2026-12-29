from rest_framework import serializers

from assesment_management.models import Assesment

from django.db.models import Sum, Avg
from answer_management.models import Answer

from question_management.models import  Question
from question_management.serializers import QuestionSerializer

class AssesmentSerializer(serializers.ModelSerializer):

  question_count=serializers.SerializerMethodField(read_only=True)
  
  questions=serializers.SerializerMethodField(read_only=True)

  completed_students = serializers.IntegerField(read_only=True)

  avg_marks = serializers.SerializerMethodField()

  class Meta:

    model=Assesment

    fields="__all__"

    read_only_fields=['id','trainer','end_time','created_at','updated_at']
    
  def get_question_count(self,obj):

    return Question.objects.filter(assesment=obj).count()
  
  def get_questions(self,obj):

    qs=Question.objects.filter(assesment=obj)

    serializer_instance=QuestionSerializer(qs,many=True)

    return serializer_instance.data

  def get_avg_marks(self, obj):

    totals = Answer.objects.filter(
        submission__assessment=obj,
        submission__status='completed'
    ).values(
        'submission_id'
    ).annotate(
        total_marks=Sum('mark')
    )

    result = totals.aggregate(
        avg_marks=Avg('total_marks')
    )

    return result['avg_marks'] or 0
    
