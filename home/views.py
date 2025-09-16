from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    template_data ={}
    template_data['title'] = 'Movies Store'
    return render(request, 'home/index.html', {'template_data': template_data})
def about(request):
    template_data ={}
    template_data['title'] = 'About'
    return render(request, 'home/about.html', {'template_data': template_data})
@login_required
def watch_later(request):
    template_data = {}
    template_data['title'] = 'Watch Later Movies'
    template_data['movies'] = request.user.watchlisted_movies.all()  # reverse lookup
    
    return render(request, 'home/watch_later.html', {'template_data': template_data})