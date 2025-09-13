from django.shortcuts import render

from .models import (
    
    HeroSection,
    Statistic, 
    AboutSection, 
    Skills, 
    Projects,
    Testimonial,
    VisionMission,
    CTASection, CTAFeature, 
    Footer,
     Navbar
      
       )

def home(request):
    nav = Navbar.objects.first()
    hero = HeroSection.objects.first()   
    stats = Statistic.objects.all()      
    about = AboutSection.objects.first() 
    skills = Skills.objects.all()
    projects = Projects.objects.all()   
     
    testimonials = Testimonial.objects.all()
    vision_mission = VisionMission.objects.first()
    cta_section = CTASection.objects.first()  
    cta_features = CTAFeature.objects.all()
    footer = Footer.objects.first()
   

    context = {
        "nav": nav,
        "hero": hero,
        "stats": stats,
        "about": about,
        "projects":projects,
        "skills": skills,
        
        "testimonials": testimonials, 
        "vision_mission": vision_mission,
        "cta_section": cta_section,
        "cta_features": cta_features,
        "footer": footer,
        
    }
    return render(request, "home.html", context)


from django.shortcuts import render, get_object_or_404


def project_detail(request, pk):
    project = get_object_or_404(Projects, pk=pk)
    return render(request, "project_detail.html", {"project": project})
