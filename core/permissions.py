from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerForPatient(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.created_by == request.user
