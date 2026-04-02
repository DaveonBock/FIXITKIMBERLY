from django.shortcuts import render

def track_status(request):
    # This view allows 'Exploring' (Interaction Type) for the user
    return render(request, 'track_status.html')