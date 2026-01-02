from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse

from src.user.models import Account
from .forms import LoginUserForm, RegisterUser, ProfileUserForm


def login_user(request):
    if request.method == 'POST':
        form = LoginUserForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = Account.objects.filter(email = email, password=password).first()
            if user:
                return redirect('HomePage')
            else:
                form.add_error(None, "Неверный никнейм или пароль")
    else:
        form = LoginUserForm()

    return render(request, 'login.html', {'form': form})

def register_user(request):
    if request.method =='POST':
        form = RegisterUser(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = form.cleaned_data['password1']
            user.save()
            return render(request, 'login.html')
    else:
        form = RegisterUser()
    return render(request, 'register.html', {'form': form})


def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('login'))


def user_edit(request, pk):
    user_obj = get_object_or_404(Account, pk=pk)

    if request.method == 'POST':
        form = ProfileUserForm(request.POST, instance=user_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Пользователь успешно обновлён.')
            return redirect('user_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = ProfileUserForm(instance=user_obj)

    return render(request, 'user/user_edit.html', {'form': form, 'user_obj': user_obj})

def user_list(request):
    search_query = request.GET.get('search', '')
    users = Account.objects.all()

    if search_query:
        users = users.filter(
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query) |
            Q(nickname__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(city__icontains=search_query) |
            Q(created_at__icontains=search_query)
        )

    paginator = Paginator(users, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'user/user_list.html', {'page_obj': page_obj, 'search_query': search_query})

def user_delete(request, pk):
    user_obj = get_object_or_404(Account, pk=pk)
    user_obj.delete()
    messages.success(request, 'Пользователь успешно удалён.')
    return redirect('user_list')