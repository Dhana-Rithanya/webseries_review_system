from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import WebSeries, Review
from django.db.models import Q
from django.shortcuts import render, get_object_or_404

#  User Signup
def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password1')
        confirm_password = request.POST.get('password2')

        if not username or not password or not confirm_password:
            return render(request, 'reviews/signup.html', {'error': 'Please fill all fields'})

        if password != confirm_password:
            return render(request, 'reviews/signup.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'reviews/signup.html', {'error': 'Username already taken'})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('home')

    return render(request, 'reviews/signup.html')

# User Login
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Debug information
        print(f"Login attempt: Username={username}, Password={'*' * len(password) if password else 'None'}")
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            print(f"Authentication successful for user: {username}")
            login(request, user)
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            print(f"Authentication failed for user: {username}")
            return render(request, 'reviews/login.html', {'error': 'Invalid username or password'})

    return render(request, 'reviews/login.html')

# User Logout
def logout_view(request):
    logout(request)
    return redirect('login')

# Home Page – Requires Login
@login_required(login_url='login')
def home(request):
    query = request.GET.get('q', '')
    lang = request.GET.get('language', '')

    series = WebSeries.objects.all()

    if query:
        series = series.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(genre__icontains=query)
        )

    if lang and lang != 'All':
        series = series.filter(language__iexact=lang)

    return render(request, 'reviews/home.html', {
        'series': series,
        'query': query,
        'lang': lang,
    })

# Series Detail Page with Review Submission
@login_required(login_url='login')
def series_detail(request, id):
    series = get_object_or_404(WebSeries, id=id)
    
    # Handle review submission
    if request.method == 'POST':
        content = request.POST.get('review')
        if content:
            try:
                # Create and save the review directly
                Review.objects.create(
                    series=series,
                    user=request.user,
                    content=content
                )
                
                # Important: Use a redirect to prevent form resubmission
                return redirect('series_detail', id=id)
            except Exception as e:
                print(f"Error creating review: {str(e)}")
                error_message = f"Error saving review: {str(e)}"
        else:
            error_message = "Review content cannot be empty."
    else:
        error_message = None
    
    # Get all reviews for this series
    reviews = Review.objects.filter(series=series).select_related('user').order_by('-created_at')
    
    context = {
        'series': series,
        'reviews': reviews,
        'error_message': error_message
    }
    
    return render(request, 'reviews/series_detail.html', context)



