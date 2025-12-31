from rest_framework.permissions import BasePermission


# class IsPatient(BasePermission):
#     def has_permission(self, request, view):
#         print("User:", request.user)
#         print("Authenticated:", request.user.is_authenticated)
#         print("Role:", getattr(request.user, 'role', None))
#         return request.user.is_authenticated and request.user.role == "PATIENT"

class IsPatient(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role.upper() == "PATIENT"




class IsDoctor(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "DOCTOR"
        )
