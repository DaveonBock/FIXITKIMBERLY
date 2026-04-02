from django.shortcuts import render

def report_issue(request):
    # This view fulfills the 'Efficiency' usability goal by keeping the form simple
    return render(request, 'report_form.html')

def success_page(request):
    # This provides 'Feedback' (Design Principle) after a user logs a fault
    return render(request, 'success.html')