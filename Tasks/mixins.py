from django.core.exceptions import PermissionDenied


class UserIsOwnerOrExecuterMixin(object):
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != self.request.user and not obj.executors.filter(id=self.request.user.id).exists():
            raise PermissionDenied
        
        return super().dispatch(request, *args, **kwargs) 