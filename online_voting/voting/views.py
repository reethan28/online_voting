from django.shortcuts import render, redirect
from .models import Candidate, Vote

def vote_page(request):

    candidates = Candidate.objects.all()

    if request.method == "POST":

        user = request.POST.get("user")
        candidate_id = request.POST.get("candidate")

        candidate = Candidate.objects.get(id=candidate_id)

        Vote.objects.create(
            user=user,
            candidate=candidate
        )

        candidate.votes += 1
        candidate.save()

        return redirect("results")

    return render(request,"vote.html",{"candidates":candidates})


def results(request):

    candidates = Candidate.objects.all()

    return render(request,"result.html",{"candidates":candidates})