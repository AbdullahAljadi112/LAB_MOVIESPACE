from django.shortcuts import render
from django.db.models import Count
from movies.models import Movie, Review
from actors.models import Actor


def home(request):
    movies = Movie.objects.order_by('-release_year')[:6]

    actors = Actor.objects.annotate(
        movie_count=Count('movies')
    ).order_by('-movie_count')[:6]

    reviews = Review.objects.order_by('-created_at')[:6]

    return render(request, 'main/home.html', {
        'movies': movies,
        'actors': actors,
        'reviews': reviews
    })