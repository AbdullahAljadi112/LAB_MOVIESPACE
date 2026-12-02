from django import forms
from .models import Movie, Review, MovieImage


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_year',
                  'category', 'age_rating', 'cast', 'featured_image']


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['text', 'score']


class MovieImageForm(forms.ModelForm):
    class Meta:
        model = MovieImage
        fields = ['image']