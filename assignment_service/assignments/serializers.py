from rest_framework import serializers
from .models import Assignment
from django.utils import timezone

class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['id','title', 'description', 'due_date', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def validate_title(self, value):
        """Ensure assignment titles are unique"""
        if self.instance:
            # If updating, exclude the current instance
            if Assignment.objects.filter(title=value).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("Assignment with this title already exists.")
        else:
            # If creating new assignment
            if Assignment.objects.filter(title=value).exists():
                raise serializers.ValidationError("Assignment with this title already exists.")
        return value

    def validate_description(self, value):
        """Ensure description is not empty"""
        if not value.strip():
            raise serializers.ValidationError("Description cannot be empty.")
        elif len(value) < 10:
            raise serializers.ValidationError("Description must be at least 10 characters long.")
        return value

    def validate_due_date(self, value):
        """Ensure due date is in the future"""
        from django.utils import timezone
        if value <= timezone.now():
            raise serializers.ValidationError("Due date must be in the future.")
        return value