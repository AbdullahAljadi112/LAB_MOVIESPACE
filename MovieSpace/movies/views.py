from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie, MovieImage
from .forms import MovieForm, ReviewForm, MovieImageForm


def all_movies(request):
    movies = Movie.objects.all()

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')
    age_rating = request.GET.get('age_rating', '')

    if search:
        movies = movies.filter(title__icontains=search)

    if category:
        movies = movies.filter(category=category)

    if age_rating:
        movies = movies.filter(age_rating=age_rating)

    return render(request, 'movies/all_movies.html', {
        'movies': movies,
        'search': search,
        'category': category,
        'age_rating': age_rating,
        'categories': Movie.CategoryChoices.choices,
        'age_ratings': Movie.AgeRatingChoices.choices
    })


def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    form = ReviewForm()

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.save()
            return redirect('movies:movie_detail', movie_id=movie.id)

    return render(request, 'movies/movie_detail.html', {
        'movie': movie,
        'form': form,
        'reviews': movie.reviews.order_by('-created_at'),
        'images': MovieImage.objects.filter(movie=movie)
    })


def add_movie(request):
    form = MovieForm()

    if request.method == 'POST':
        form = MovieForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('movies:all_movies')

    return render(request, 'movies/movie_form.html', {
        'form': form,
        'title': 'Add Movie'
    })


def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    form = MovieForm(instance=movie)
    image_form = MovieImageForm()

    if request.method == 'POST':

        if 'save_movie' in request.POST:
            form = MovieForm(request.POST, request.FILES, instance=movie)

            if form.is_valid():
                form.save()
                return redirect('movies:movie_detail', movie_id=movie.id)

        elif 'add_image' in request.POST:
            image_form = MovieImageForm(request.POST, request.FILES)

            if image_form.is_valid():
                image = image_form.save(commit=False)
                image.movie = movie
                image.save()
                return redirect('movies:edit_movie', movie_id=movie.id)

    return render(request, 'movies/movie_form.html', {
        'movie': movie,
        'form': form,
        'image_form': image_form,
        'images': MovieImage.objects.filter(movie=movie),
        'title': 'Edit Movie'
    })


def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    if request.method == 'POST':
        movie.delete()
        return redirect('movies:all_movies')

    return render(request, 'movies/delete_movie.html', {
        'movie': movie
    })


def delete_movie_image(request, movie_id, image_id):
    image = get_object_or_404(
        MovieImage, id=image_id, movie_id=movie_id
    )

    if request.method == 'POST':
        image.delete()

    return redirect('movies:edit_movie', movie_id=movie_id)