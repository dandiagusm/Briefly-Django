from django import forms

class ArticleForm(forms.Form):
    url = forms.URLField(required=False, label='Article URL')
    text = forms.CharField(widget=forms.Textarea, required=False, label='Paste Article Text')
