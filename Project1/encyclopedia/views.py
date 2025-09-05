from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
import markdown2
import random
from . import util

from django import forms

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    entry_content = util.get_entry(title)
    if entry_content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        })
    else:
        entry_content=markdown2.markdown(entry_content)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": entry_content
        })

def search(request):
    query = request.GET.get("q", "").strip()
    entries = util.list_entries()
    if query in entries:
        return HttpResponseRedirect(reverse("entry", args=[query]))

    matching_entries = [entry for entry in entries if query.lower() in entry.lower()]
    return render(request, "encyclopedia/search.html", {
        "query": query,
        "matching_entries": matching_entries
    })

class NewForm(forms.Form):
    title=forms.CharField(label="title")
    content=forms.CharField(label="content", widget=forms.Textarea)

def new_page(request):
    if request.method == "POST":
        form=NewForm(request.POST)
        if form.is_valid():
            title=form.cleaned_data["title"]
            content=form.cleaned_data["content"]

            entries=util.list_entries()
            if title.lower() in (entry.lower() for entry in entries):
                return render(request, "encyclopedia/new_page.html",{
                    "error": "This page already exists",
                    "form": form
                })
            util.save_entry(title, content)
            return HttpResponseRedirect(reverse("entry", args=[title]))
    else:
        form=NewForm()

    return render(request, "encyclopedia/new_page.html",{
        "form": form
    })

def edit(request, title):
    if request.method == "POST":
        form = NewForm(request.POST)
        if form.is_valid():
            content=form.cleaned_data["content"]
            title=form.cleaned_data["title"]
            util.save_entry(title, content)
            return HttpResponseRedirect(reverse("entry", args=[title]))
    else:
        entry_content=util.get_entry(title)
        form=NewForm(initial={"title": title, "content": entry_content})
        form.fields["title"].widget.attrs['readonly'] = True
    return render(request, "encyclopedia/edit.html", {
        "form": form,
        "title": title
    })

def random_entry(request):
    entries=util.list_entries()
    title=random.choice(entries)
    return HttpResponseRedirect(reverse("entry", args=[title]))

def delete(request):
    if request.method=="POST":
        titles=request.POST.getlist("title") 
        util.delete_entries(*titles)
        return HttpResponseRedirect(reverse("index"))
    else:
        entries=util.list_entries()
        return render(request, "encyclopedia/delete.html", {
            "entries": entries
        })