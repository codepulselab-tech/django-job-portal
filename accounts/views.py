from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def dashboard(request):
    jobs = request.user.jobs.prefetch_related("applications")
    return render(request, "accounts/dashboard.html", {"jobs": jobs})