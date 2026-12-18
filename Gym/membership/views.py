from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import Gym
from .forms import GymForm


def member_create(request):
    if request.method == "POST":
        form = GymForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = GymForm()
    return render(request, 'member-form.html', {'form': form})


def member_update(request, pk):
    member = get_object_or_404(Gym, pk=pk)
    if request.method == "POST":
        form = GymForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('member_list')
    else:
        form = GymForm(instance=member)
    return render(request, 'member-form.html', {'form': form})


def member_delete(request, pk):
    member = get_object_or_404(Gym, pk=pk)
    if request.method == "POST":
        member.delete()
        return redirect('member_list')
    return render(request, 'member_confirm_delete.html', {'member': member})


class MemberListView(ListView):
    model = Gym
    template_name = 'member_list.html'
    context_object_name = 'members'


class MemberDetailView(DetailView):
    model = Gym
    template_name = 'member_detail.html'
    context_object_name = 'member'