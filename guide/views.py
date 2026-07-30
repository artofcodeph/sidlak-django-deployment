from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q
from .models import Guide


# Create your views here. equivalent controller 
def index(request):
    query = request.GET.get('q', '').strip()
    if query:
        guides = Guide.objects.filter(
            Q(full_name__icontains=query) |
            Q(area__icontains=query) |
            Q(specialization__icontains=query)
        )
    else:
        guides = Guide.objects.all()

    # Process specialization field into a list of tags for rendering
    for guide in guides:
        if guide.specialization:
            guide.specs_list = [s.strip() for s in guide.specialization.split(",") if s.strip()]
        else:
            guide.specs_list = []

    context = {
        'tour_guides': guides,
        'search_query': query,
    }

    # return HttpResponse("<h1>Hello Sidlak!</h1>")
    return render(request, 'tour_guides/index.html', context)

