from django.urls import path, include
from .views import AssignmentListCreateAPIView

urlpatterns = [
    path('', AssignmentListCreateAPIView.as_view(), name='assignment-list-create'),
    path('<int:pk>/', AssignmentListCreateAPIView.as_view(), name='assignment-detail-update'),
]