import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer
from .api_clients import get_user_profile, get_assignment


class TaskListCreateView(APIView):
    """
    Handles listing all tasks and creating new tasks
    """

    def get(self, request):
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    def post(self, request):
        auth_token = request.headers.get("Authorization")
        if not auth_token:
            return Response({"error": "Authorization header required"}, status=status.HTTP_401_UNAUTHORIZED)

        # ✅ Verify User
        user_response = get_user_profile(auth_token)
        if "error" in user_response:
            return Response({"error": user_response["error"]}, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        user_id = user_response.get("id")
        if not user_id:
            return Response({"error": "User ID not found"}, status=status.HTTP_400_BAD_REQUEST)

        # ✅ Verify Assignment
        assignment_id = request.data.get("assignment_id")
        if not assignment_id:
            return Response({"error": "assignment_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        assignment_response = get_assignment(assignment_id)
        if "error" in assignment_response:
            return Response({"error": assignment_response["error"]}, status=status.HTTP_400_BAD_REQUEST)

        # Prepare task data
        data = request.data.copy()
        data["user_id"] = user_id

        serializer = TaskSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskDetailView(APIView):
    """
    Handles retrieving, updating, and deleting a specific task
    """

    def get_object(self, pk):
        try:
            return Task.objects.get(pk=pk)
        except Task.DoesNotExist:
            return None

    def get(self, request, pk):
        task = self.get_object(pk)
        if not task:
            return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = TaskSerializer(task)
        return Response(serializer.data)

    def put(self, request, pk):
        task = self.get_object(pk)
        if not task:
            return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = TaskSerializer(task, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        task = self.get_object(pk)
        if not task:
            return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

        task.delete()
        return Response({"message": "Task deleted"}, status=status.HTTP_204_NO_CONTENT)
