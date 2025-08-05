from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from . import util
from django import forms
import random, os
import markdown2


class NewEntryForm(forms.Form):
    title = forms.CharField(label="Title")
    newEntry = forms.CharField(widget=forms.Textarea(attrs={
        'style': 'display: block; height:60vh;'}))

def index(request):
    r_title=request.GET.get('q',None)
    if r_title:
        return entry(request,r_title) 
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request,title):
    if util.get_entry(title)==None:
        lsSubs=[]
        availEntries=util.list_entries()
        lsSubs.extend(e for e in availEntries if title.lower() in e.lower())
        if len(lsSubs)>0:
            return render(request,"encyclopedia/index.html", {
                "entries":lsSubs,
                "filter": len(lsSubs) if len(lsSubs)<len(availEntries) else None,
                "t":title
                })
        else:
            notice=markdown2.markdown(f"#Error\n\n **{title}**, the requested page doesn't exist")
            return render(request, "encyclopedia/entry.html",{
                "entry":notice,
                "t":title
                })
            # return HttpResponseRedirect("/wiki")
    return render(request,"encyclopedia/entry.html",{
        "entry":markdown2.markdown(util.get_entry(title)),
        "t":title
        })

def savFile(filePath,title,entry):
    with open(filePath,"w") as file:
        file.write(f"# {title}\n\n")
        file.write(f" {entry}\n")
    

def new_entry(request,title=None):
    if request.method=="POST":
        form=NewEntryForm(request.POST)
        if form.is_valid():
            newEntry=form.cleaned_data["newEntry"]
            title = form.cleaned_data["title"]
            filePath = os.path.join("entries",title+".md")
            if os.path.isfile(filePath):
                notice=markdown2.markdown(f"#Error\n\n **{title}**, already exists.")
                return render(request, "encyclopedia/entry.html",{
                    "entry":notice,
                    "t":title
                    })
            else:
                savFile(filePath,title,entry=newEntry)
            return entry(request,title)
    else:
        return render(request,"encyclopedia/new_entry.html",{
            "form":NewEntryForm()})

def aleat(request):
     alea=random.choice(util.list_entries())
     return entry(request,alea)
 
def edit(request,title):
    if request.method=="POST":
        form=NewEntryForm(request.POST)
        if form.is_valid():
            newEntry=form.cleaned_data["newEntry"]
            title = form.cleaned_data["title"]
            filePath = os.path.join("entries",title+".md")
            with open(filePath,"w") as file:
                file.write(f"{newEntry}")
            
            return HttpResponseRedirect(f"/wiki/{title}")
        else:
            form=NewEntryForm(initial={"title":title,"newEntry":util.get_entry(title),
                               })
            return render(request,"encyclopedia/new_entry.html",{
                "form":form})
