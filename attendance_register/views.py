from django.shortcuts import render

# Create your views here.
def about(request):
    return render(request, 'about.html')
def event_details(request):
    return render(request, 'event_details.html')
def events_list(request):
    return render(request, 'events_list.html')
def home(request):
    return render(request, 'home.html')
