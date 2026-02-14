from django import forms
from .models import Student, Topic, Score

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name']


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['name']


class ScoreForm(forms.ModelForm):
    class Meta:
        model = Score
        fields = ['student', 'topic', 'marks']
