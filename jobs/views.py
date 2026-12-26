from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ApplicationForm, JobForm
from .models import Job


def job_list(request):
    jobs = Job.objects.select_related("owner")
    job_type = request.GET.get("type")
    tag = request.GET.get("tag")

    if job_type in Job.JobType.values:
        jobs = jobs.filter(job_type=job_type)
    if tag in Job.Tag.values:
        jobs = jobs.filter(tag=tag)

    return render(
        request,
        "jobs/job_list.html",
        {
            "jobs": jobs,
            "job_types": Job.JobType.choices,
            "tags": Job.Tag.choices,
            "active_type": job_type,
            "active_tag": tag,
        },
    )


def job_detail(request, pk):
    job = get_object_or_404(Job.objects.select_related("owner"), pk=pk)
    form = ApplicationForm()
    return render(request, "jobs/job_detail.html", {"job": job, "form": form})


def job_apply(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if request.method != "POST":
        return redirect(job)

    form = ApplicationForm(request.POST)
    if form.is_valid():
        application = form.save(commit=False)
        application.job = job
        application.save()
        return render(request, "jobs/apply_done.html", {"job": job})

    return render(request, "jobs/job_detail.html", {"job": job, "form": form})


@login_required
def job_create(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.owner = request.user
            job.save()
            return redirect(job)
    else:
        form = JobForm()
    return render(request, "jobs/job_form.html", {"form": form, "is_edit": False})


@login_required
def job_update(request, pk):
    job = get_object_or_404(Job, pk=pk, owner=request.user)
    if request.method == "POST":
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect(job)
    else:
        form = JobForm(instance=job)
    return render(
        request,
        "jobs/job_form.html",
        {"form": form, "is_edit": True, "job": job},
    )


@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk, owner=request.user)
    if request.method == "POST":
        job.delete()
        return redirect("jobs:job_list")
    return render(request, "jobs/job_confirm_delete.html", {"job": job})