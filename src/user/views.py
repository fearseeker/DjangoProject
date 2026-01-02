from django.shortcuts import render

def profile(request):
    return render(request, 'user/profile.html')

def edit_profile(request):
    return render(request, 'user/edit_profile.html')