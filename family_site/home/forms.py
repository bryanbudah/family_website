from django import forms
from .models import Gallery, Article

class GalleryForm(forms.ModelForm):
    class Meta:
        model = Gallery
        fields = ['image', 'caption']
        widgets = {
            'caption': forms.TextInput(attrs={'placeholder': 'Optional caption'}),
        }


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Article Title'}),
            'content': forms.Textarea(attrs={'placeholder': 'Write your article here...', 'rows': 4}),
        }
