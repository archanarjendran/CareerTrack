
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

from .models import JobApplication
from .forms import JobApplicationForm, RegisterForm


@login_required
def dashboard(request):

    user_jobs = JobApplication.objects.filter(
        user=request.user
    ).order_by('-created_at')

    all_jobs = user_jobs

    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    type_filter = request.GET.get('job_type', '')

    if search_query:
        all_jobs = all_jobs.filter(
            Q(company_name__icontains=search_query) |
            Q(job_title__icontains=search_query)
        )

    if status_filter:
        all_jobs = all_jobs.filter(status=status_filter)

    if type_filter:
        all_jobs = all_jobs.filter(job_type=type_filter)

    paginator = Paginator(all_jobs, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    query_params = request.GET.copy()
    query_params.pop('page', None)

    context = {
        'jobs': page_obj,
        'page_obj': page_obj,
        'query_params': query_params.urlencode(),

        'total_jobs': user_jobs.count(),
        'applied': user_jobs.filter(status='Applied').count(),
        'interviews': user_jobs.filter(status='Interview Scheduled').count(),
        'selected': user_jobs.filter(status='Selected').count(),
        'rejected': user_jobs.filter(status='Rejected').count(),

        'search_query': search_query,
        'status_filter': status_filter,
        'type_filter': type_filter,

        'job_types': user_jobs.exclude(
            job_type=''
        ).values_list('job_type', flat=True).distinct(),
    }

    return render(request, 'jobs/dashboard.html', context)


@login_required
def add_job(request):

    form = JobApplicationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        job = form.save(commit=False)
        job.user = request.user
        job.save()

        messages.success(
            request,
            'Job application added successfully!'
        )

        return redirect('dashboard')

    return render(request, 'jobs/job_form.html', {'form': form})


@login_required
def edit_job(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    form = JobApplicationForm(
        request.POST or None,
        instance=job
    )

    if request.method == 'POST' and form.is_valid():

        form.save()

        messages.success(
            request,
            'Job application updated successfully!'
        )

        return redirect('dashboard')

    return render(request, 'jobs/job_form.html', {'form': form})


@login_required
def job_details(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'jobs/job_details.html',
        {'job': job}
    )


@login_required
def delete_job(request, pk):

    job = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        job.delete()

        messages.success(
            request,
            'Job application deleted successfully!'
        )

        return redirect('dashboard')

    return render(
        request,
        'jobs/delete_confirm.html',
        {'job': job}
    )


def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Account created successfully!'
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'jobs/register.html', {'form': form})


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'jobs/login.html')


@login_required
def user_logout(request):

    logout(request)
    return redirect('login')
