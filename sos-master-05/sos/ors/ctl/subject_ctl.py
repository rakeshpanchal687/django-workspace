from django.shortcuts import render

from .base_ctl import BaseCtl
from ..models import  Subject
from ..service.course_service import CourseService
from ..service.subject_service import SubjectService
from ..utility.data_validator import DataValidator


class SubjectCtl(BaseCtl):

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False

        if DataValidator.is_null(request.POST.get('name', '')):
            input_error['name'] = 'Name is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('description', '')):
            input_error['description'] = 'Description is required'
            input_error['error'] = True

        if DataValidator.is_null(request.POST.get('course_id', '')):
            input_error['course_id'] = 'course_id is required'
            input_error['error'] = True

        return input_error['error']

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['name'] = request.POST.get('name')
        self.form['description'] = request.POST.get('description')
        self.form['course_id'] = request.POST.get('course_id')

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.name = self.form['name']
        obj.description = self.form['description']
        obj.course_id = self.form['course_id']
        obj.course_name = CourseService().get(self.form['course_id']).name
        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['name'] = obj.name
        self.form['description'] = obj.description
        self.form['course_id'] = obj.course_id
        self.form['course_name'] = obj.course_name

    def display(self, request, id=0):

        if id > 0:
            subject = self.get_service().get(id)
            self.model_to_form(subject)

        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):

        try:
            subject = self.form_to_model(Subject())
            self.get_service().save(subject)

            self.form['error'] = False

            if self.form['id'] > 0:
                self.form['message'] = 'Subject Updated Successfully...!!!'
            else:
                self.form['message'] = 'Subject Added Successfully...!!!'

        except Exception as e:
            self.form['error'] = True
            self.form['message'] = str(e)

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return SubjectService()

    def get_template(self):
        return 'subject.html'