from django.shortcuts import render, redirect, get_object_or_404
from .models import Actor
from .forms import ActorForm


def all_actors(request):
    actors = Actor.objects.all()
    search = request.GET.get('search', '')

    if search:
        actors = actors.filter(name__icontains=search)

    return render(request, 'actors/all_actors.html', {
        'actors': actors,
        'search': search
    })


def actor_detail(request, actor_id):
    actor = get_object_or_404(Actor, id=actor_id)

    return render(request, 'actors/actor_detail.html', {
        'actor': actor
    })


def add_actor(request):
    form = ActorForm()

    if request.method == 'POST':
        form = ActorForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('actors:all_actors')

    return render(request, 'actors/add_actor.html', {
        'form': form
    })


def edit_actor(request, actor_id):
    actor = get_object_or_404(Actor, id=actor_id)
    form = ActorForm(instance=actor)

    if request.method == 'POST':
        form = ActorForm(request.POST, request.FILES, instance=actor)

        if form.is_valid():
            form.save()
            return redirect('actors:actor_detail', actor_id=actor.id)

    return render(request, 'actors/edit_actor.html', {
        'form': form,
        'actor': actor
    })


def delete_actor(request, actor_id):
    actor = get_object_or_404(Actor, id=actor_id)

    if request.method == 'POST':
        actor.delete()
        return redirect('actors:all_actors')

    return render(request, 'actors/delete_actor.html', {
        'actor': actor
    })