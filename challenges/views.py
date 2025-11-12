from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

# Create your views here.


monthly_challenges = {
    "january": "go to the gym daily",
    "february": "learn python django for at least 20 minutes daily",
    "march" : "eat healthy food daily",
    "april" : "eat healthy food daily",
    "may" : "eat healthy food daily",
    "june" : "eat healthy food daily",
    "july" : "eat healthy food daily",
    "august" : "eat healthy food daily",
    "september" : "eat healthy food daily",
    "october" : "eat healthy food daily",
    "november" : "eat healthy food daily",
    "december" : None
    }


def index(request):
 months = list(monthly_challenges.keys())
 
 return render(request,"challenges/index.html",{
  "months":months
 })




def monthly_challenge(request,month):
 try:
  challenge_text = monthly_challenges[month]
  return render(request, "Challenges/Challenges.html", {
   "text": challenge_text,
   "month_name": month
  })
 
 except:
  return HttpResponseNotFound("<h1> THIS MONTH IS NOT SUPPORTED </h1>")
 

def monthly_challenge_by_number(request,month):
 months = list(monthly_challenges.keys())


 if month > len(months):
  return HttpResponseNotFound("invalid month")
 
 redirect_month = months[month - 1]
 redirect_path = reverse("month-challenge", args=[redirect_month])
 return HttpResponseRedirect(redirect_path)


 
