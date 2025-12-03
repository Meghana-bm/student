from django.shortcuts import render
from django.views.generic import View
from stud_record.models import Studentmodel

# Create your views here.

class CreateStudentView(View):

    def get(self,request):

        return render(request,"add_student.html")

    def post(self,request):

        print(request.POST)

        Studentmodel.objects.create(name=request.POST.get('name'),
                                    roll_no=request.POST.get('roll_no'),
                                    dept=request.POST.get('dept'),
                                    email=request.POST.get('email'),
                                    marks=request.POST.get('marks'))
                                
        return render(request,"add_student.html")

class ListStudentView(View):
    
    def get(self,request):

        data = Studentmodel.objects.all()

        return render(request,"list_student.html",{"data":data})

class UpdateStudentView(View):

    def get(self,request,**kwargs):

        update_id = kwargs.get("pk")

        data = Studentmodel.objects.get(id=update_id)

        return render(request,"update_student.html",{"data":data})

    def post(self,request,**kwargs):

        update_id = kwargs.get("pk")

        data = Studentmodel.objects.get(id=update_id)

        print(request.POST)

        data.name = request.POST.get("username")

        data.role = request.POST.get("userrole")

        data.place = request.POST.get("userplace")

        data.salary = request.POST.get("usersalary")

        data.save()

        return render(request,"update_student.html")

class DltStudentView(View):

    def get(self,request,**kwargs):

        delete_id = kwargs.get("pk")

        stud_data=Studentmodel.objects.get(id=delete_id)

        stud_data.delete()

        return redirect('list')

class RetrieveStudentView(View):
    
    def get(self,request,**kwargs):

        retrieve_id = kwargs.get("pk")

        data = Studentmodel.objects.get(id=retrieve_id)

        return render(request,"details.html",{"data":data})