from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Weight
from .forms import WeightForm
from django.core.paginator import Paginator
from datetime import datetime


def sign_up(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect('weightlist')
        else:
            messages.error(request, "Signup failed. Check your details.")
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


def login_page(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('weightlist')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'loginpage.html', {'form': form})


from datetime import date

@login_required
def weight_add(request):
    today = date.today()
    if Weight.objects.filter(user=request.user, date=today).exists():
        messages.error(request, "You already added weight today")
        return redirect('weightlist')
    if request.method == 'POST':
        form = WeightForm(request.POST)
        if form.is_valid():
            w = form.save(commit=False)
            w.user = request.user
            w.save()
            return redirect('weightlist')
    else:
        form = WeightForm()
    return render(request, 'weightadd.html', {'form': form})


@login_required
def weight_list(request):
    weights = Weight.objects.filter(user=request.user).order_by('-date')
    start = request.GET.get('start')
    end = request.GET.get('end')
    if start:
        start = datetime.strptime(start , "%Y-%m-%d").date()
        weights = weights.filter(date__gte=start)
    if end:
        end = datetime.strptime(end, "%Y-%m-%d").date()
        weights = weights.filter(date__lte=end)
    paginator = Paginator(weights, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {'weight': page_obj,'start': start,'end': end}
    return render(request, 'weightlist.html', context)


@login_required
def weight_edit(request, pk):
    weight = get_object_or_404(Weight, pk=pk, user=request.user)
    if request.method == 'POST':
        form = WeightForm(request.POST, instance=weight)
        if form.is_valid():
            form.save()
            messages.success(request, "Weight updated successfully!")
            return redirect('weightlist')
    else:
        form = WeightForm(instance=weight)
    return render(request, 'weightedit.html', {'form': form})

@login_required
def weight_delete(request, pk):
    weight = get_object_or_404(Weight, pk=pk, user=request.user)
    if request.method == 'POST':
        weight.delete()
        messages.success(request, "Weight deleted successfully!")
        return redirect('weightlist')
    return render(request, 'weightdelete.html', {'weight': weight})

@login_required
def logout_page(request):
    logout(request)
    return redirect('loginpage')

# Create your views here.
