from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.users.models import UserProfile
from apps.items.models import Item

def home(request):
    context = {
        'total_users': UserProfile.objects.count(),
        'total_items': Item.objects.count(),
    }
    return render(request, 'home.html', context)

@login_required
def dashboard(request):
    context = {
        'user_count': UserProfile.objects.count(),
        'item_count': Item.objects.count(),
        'my_items': Item.objects.filter(created_by=request.user)[:5],
    }
    return render(request, 'dashboard.html', context)