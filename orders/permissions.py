from rest_framework.permissions import BasePermission

class IsSeller(BasePermission):
    """
    Allows access only to users in the 'Seller' group.
    """
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Seller').exists()

class IsConfirmer(BasePermission):
    """
    Allows access only to users in the 'Confirmer' group.
    """
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Confirmer').exists()

class IsShipping(BasePermission):
    """
    Allows access only to users in the 'Shipping/Logistics' group.
    """
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Shipping/Logistics').exists()

class IsAccounting(BasePermission):
    """
    Allows access only to users in the 'Accounting' group.
    """
    def has_permission(self, request, view):
        return request.user.groups.filter(name='Accounting').exists()
