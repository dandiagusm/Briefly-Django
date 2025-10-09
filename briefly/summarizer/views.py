from django.shortcuts import render
from .forms import ArticleForm
from .utils import get_summary
import requests
from bs4 import BeautifulSoup

def home(request):
    summary = None
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data['text']
            url = form.cleaned_data['url']

            if url and not text:
                # Fetch article text from URL
                res = requests.get(url)
                soup = BeautifulSoup(res.text, 'html.parser')
                paragraphs = soup.find_all('p')
                text = ' '.join(p.get_text() for p in paragraphs)

            if text:
                summary = get_summary(text)
    else:
        form = ArticleForm()

    return render(request, 'summarizer/home.html', {'form': form, 'summary': summary})
