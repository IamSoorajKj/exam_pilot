
from rest_framework import serializers
from answer_management.models import Answer

class ResultAnswerSerializer(serializers.ModelSerializer):

    question_title = serializers.CharField(
        source='question.title',
        read_only=True
    )

    max_marks = serializers.DecimalField(
        source='question.max_marks',
        max_digits=5,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = Answer
        fields = [
            'id',
            'question',
            'question_title',
            'answer',
            'mark',
            'max_marks',
            'remark'
        ]
