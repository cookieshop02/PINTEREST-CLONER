
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate,logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from .models import CatImage, Board
from django.contrib.auth.decorators import login_required

# Home feed
@login_required
def feed(request):
    # All cat pins
    images = CatImage.objects.all().order_by('-uploaded_at')

    # Saved pins of logged-in user
    saved_images = request.user.saved_pins.all().order_by('-uploaded_at')

    return render(request, "cats/feed.html", {
        "images": images,
        "saved_images": saved_images
    })

# Register
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("feed")
    else:
        form = RegisterForm()
    return render(request, "cats/register.html", {"form": form})

# Login
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("feed")
    else:
        form = AuthenticationForm()
    return render(request, "cats/login.html", {"form": form})

# Logout
def logout_view(request):
    logout(request)
    return redirect("login")

# Profile
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from .models import Board, CatImage

def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)  # safer than .get()
    boards = Board.objects.filter(user=profile_user)
    images = CatImage.objects.filter(user=profile_user)
    return render(request, "cats/profile.html", {
        "profile_user": profile_user,
        "boards": boards,
        "images": images
    })

# Create your views here.
from .forms import CatImageForm, BoardForm
from django.contrib.auth.decorators import login_required

# Upload cat image
@login_required
def upload_image(request):
    if request.method == "POST":
        form = CatImageForm(request.POST, request.FILES)
        if form.is_valid():
            cat_image = form.save(commit=False)
            cat_image.user = request.user
            cat_image.save()
            return redirect('feed')
    else:
        form = CatImageForm()
    return render(request, 'cats/upload_image.html', {'form': form})

# Create new board
@login_required
def create_board(request):
    if request.method == "POST":
        form = BoardForm(request.POST)
        if form.is_valid():
            board = form.save(commit=False)
            board.user = request.user
            board.save()
            return redirect('profile', username=request.user.username)
    else:
        form = BoardForm()
    return render(request, 'cats/create_board.html', {'form': form})

from django.shortcuts import get_object_or_404
from django.contrib import messages

@login_required
def delete_image(request, image_id):
    cat_image = get_object_or_404(CatImage, id=image_id)

    # Only the owner can delete their image
    if cat_image.user != request.user:
        messages.error(request, "You cannot delete this image.")
        return redirect('feed')

    if request.method == "POST":
        cat_image.delete()
        messages.success(request, "Pin deleted successfully!")
        return redirect('feed')

    return render(request, 'cats/delete_image.html', {'cat_image': cat_image})

from django.http import JsonResponse

@login_required
def save_pin(request, image_id):
    pin = get_object_or_404(CatImage, id=image_id)
    
    if request.user in pin.saved_by.all():
        pin.saved_by.remove(request.user)  # Unsave if already saved
        saved = False
    else:
        pin.saved_by.add(request.user)
        saved = True
        
    return JsonResponse({"saved": saved, "total_saves": pin.saved_by.count()})
@login_required
def saved_pins(request):
    saved_images = request.user.saved_pins.all().order_by('-uploaded_at')
    return render(request, "cats/saved_pins.html", {"saved_images": saved_images})
