from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect

def superuser_required(view_fun):
    """Allow authenticated superusers to change data; all others remain read-only."""
    @wraps(view_fun)
    def wrapper(request,*args,**kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if not request.user.is_superuser:
            raise PermissionDenied("Only admins can add, update or delete content.")
        return view_fun(request,*args,**kwargs)
    return wrapper