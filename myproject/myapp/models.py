from django.db import models

class ProjectModel(models.Model):
    STATUS_TYPE=[
        ('pending','Pending'),
        ('ongoing','Ongoing'),
        ('completed','Completed')
    ]
    project_name=models.CharField(max_length=100,null=True)
    description=models.TextField(null=True)
    status_type=models.CharField(choices=STATUS_TYPE,max_length=10,null=True)
    deadline=models.DateField(null=True)

    def __str__(self):
        return self.project_name

