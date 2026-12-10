from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions,authentication

from submissions_management.models import Submission
from result_management.serializers import ResultAnswerSerializer


class StudentResultView(APIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, submission_id):

        # Get the submission of the logged-in student
        submission = Submission.objects.filter(
            id=submission_id,
            student=request.user,
            status='completed'
        ).first()

        if not submission:
            return Response(
                {"error": "Submission not found"},
                status=404
            )

        # Get all answers
        answers = submission.answers.all()

        # Check whether all answers are evaluated
        if not answers.exists() or answers.filter(mark__isnull=True).exists():
            return Response(
                {"error": "Result is not available yet"},
                status=400
            )

        # Serialize answers
        serializer = ResultAnswerSerializer(answers, many=True)

        # Calculate total marks
        total_marks = sum(answer.mark for answer in answers)

        # Calculate maximum marks
        maximum_marks = sum(
            answer.question.max_marks for answer in answers
        )

        return Response({
            "assessment": submission.assessment.title,
            "total_marks": total_marks,
            "maximum_marks": maximum_marks,
            "answers": serializer.data
        })
