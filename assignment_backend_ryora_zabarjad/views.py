from django.shortcuts import render
from .forms import PostForm
from api.models import User

def index(request):
    # Fetch all user objects from the database
    users = User.objects.all()
    context = {
        'page_title': 'List User',
        'users': users
    }
    return render(request, 'assignment_backend_ryora_zabarjad/index.html', context)

def user_list(request):
    

    # Pass the QuerySet to the template context
    context = {
        
    }

    return render(request, 'myapp/user_list.html', context)

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            # Save the new post. The user ID is added here before saving.
            post = form.save(commit=False)
            post.userId = request.user  # Assumes the user is authenticated
            post.save()
            return redirect('post_list')  # Redirect to a new page after success
    else:
        form = PostForm()

    return render(request, 'assignment_backend_ryora_zabarjad/create_post.html', {'form': form})
