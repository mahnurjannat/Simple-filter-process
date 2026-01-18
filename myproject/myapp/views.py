from django.shortcuts import render
from myapp.models import *

def projectlistpage(req):

    pending_data=ProjectModel.objects.filter(status_type='pending')
    ongoing_data=ProjectModel.objects.filter(status_type='ongoing')
    completed_data=ProjectModel.objects.filter(status_type='completed')


    status = req.GET.get('status_type')

    if status:
        status_data=ProjectModel.objects.filter(status_type=status)
    else:
        status_data=ProjectModel.objects.all()


    context={
        'pending_data': pending_data,
        'ongoing_data': ongoing_data,
        'completed_data': completed_data,
        'status_data':status_data,
    }

    return render(req,'project-list.html',context)
