from django.db import models

from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField

class Navbar(models.Model):
    logo=models.FileField(upload_to="nav_imag/", blank=True)
    name = models.CharField(max_length=200, default="Opeyemi Adebayo")

class HeroSection(models.Model):
    first_name = models.CharField(max_length=200, default="Opeyemi")
    last_name = models.CharField(max_length=200, default="Adebayo")
    job = models.CharField(max_length=200, default="DJANGO WEB DEVELOPERl")
    title_sub = models.CharField(max_length=200, blank=True)
    download_button_text = models.CharField(max_length=50, default="Download Cv")
    download_button_link = models.URLField(blank=True)
    hire_me_button_text = models.CharField(max_length=50, default="Hire me")
    hire_me_button_link = models.URLField(blank=True)
    image = models.FileField(upload_to="hero_img/", blank=False, null=True)

    def __str__(self):
        return self.first_name

class Statistic(models.Model):
    number = models.CharField(max_length=50)
    description = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.number} - {self.description}"




class AboutSection(models.Model):
    head = models.CharField(
        max_length=200,
        default="Hi, I'm Opeyemi Adebayo"
    )
    sub_head = models.CharField(
        max_length=200,
        default="Full-Stack Web Developer"
    )
    description = models.TextField(
        default=(
            "I am a full-stack developer with expertise in building modern web applications "
            "using Django and React, as well as mobile applications using Flutter and React Native. "
            "I focus on creating scalable, responsive, and user-friendly solutions for businesses "
            "and individuals. My passion is turning complex problems into seamless digital experiences."
        )
    )
    def __str__(self):
        return self.head





class Skills(models.Model):
    title = models.CharField(
        max_length=100,
        default="Full-Stack Development"
    )
    description = models.TextField(
        default=(
            "I am proficient in building responsive and modern web applications "
            "using HTML, CSS, JavaScript, React, and Django. I also develop "
            "cross-platform mobile applications using Flutter and React Native, "
            "creating seamless experiences on both web and mobile."
        )
    )
    svg_icon = models.FileField(upload_to="svg/", blank=True, null=True)
    color_from = models.CharField(
        max_length=7,
        default="#34D399"  # Tailwind green-400
    )
    color_to = models.CharField(
        max_length=7,
        default="#10B981"  # Tailwind green-500
    )

    def __str__(self):
        return self.title




'''class stat(models.Model):
    number = models.CharField(max_length=50)
    description = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.number} - {self.description}" '''




class Projects(models.Model):
    name = models.CharField(max_length=100, default="My Portfolio Project")
    description = RichTextUploadingField(max_length=200, default="A modern web or mobile application demonstrating my skills in full-stack development.")
    url = models.URLField(blank=True, default="https://example.com")
    url_2 = models.CharField(max_length=100, default="https://github.com/username/project")
    photo = models.ImageField(upload_to='projects/', default='media/tutors/m.jpg') 

    def __str__(self):
        return self.name

class ProjectPhoto(models.Model):
    project = models.ForeignKey(Projects, on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField(upload_to="projects/photos/")
    caption = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.project.name} - Photo {self.id}"

class Testimonial(models.Model):
    name = models.CharField(max_length=100, default="John Doe")
    company = models.CharField(max_length=100, default="Tech Company")
    photo = models.ImageField(upload_to='testimonials/', default='media/hero_img/a.jpg') 
    rating = models.PositiveSmallIntegerField(default=5)  # 1 to 5
    content = models.TextField(default="Elizabeth is a highly skilled developer with a great eye for detail and a strong work ethic. She delivered our project ahead of schedule and with excellent quality.")

    def __str__(self):
        return f"{self.name} - {self.company}"


class VisionMission(models.Model):
    vision_title = models.CharField(max_length=100, default="My Vision")
    vision_text = models.TextField(default="To become a leading web and mobile app developer, creating innovative, responsive, and user-friendly applications that solve real-world problems.")
    mission_title = models.CharField(max_length=100, default="My Mission")
    mission_text = models.TextField(default="To continuously enhance my skills, deliver high-quality applications, and help businesses and individuals bring their ideas to life through technology.")

    def __str__(self):
        return "Vision & Mission"




class CTASection(models.Model):
    badge_text = models.CharField(
        max_length=100,
        default="Let's Build Something Great"
    )
    heading_main = models.CharField(
        max_length=200,
        default="Transforming Ideas"
    )
    heading_gradient = models.CharField(
        max_length=200,
        default="Into Reality"
    )
    subtext = models.TextField(
        default="I’m a passionate web and mobile developer specializing in creating modern, scalable, and user-friendly digital solutions. Let’s work together to bring your vision to life."
    )
    button_text = models.CharField(
        max_length=100,
        default="Hire Me"
    )
    button_url = models.URLField(
        default="https://wa.me/9078768912"
    )

    hire_url = models.URLField(
        default="https://wa.me/9078768912"
    )
    def __str__(self):
        return "CTA Section"


class CTAFeature(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon_svg = models.TextField(
        help_text="Paste raw SVG code here (e.g. code, responsive, speed icons)"
    )
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']


class Blog(models.Model):
    title = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='testimonials/')
    content = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.university}"





class Footer(models.Model):
    name = models.CharField(
        max_length=255,
        default="Opeyemi Adebayo"
    )
    description = models.TextField(
        default="Showcasing my skills and projects in web and mobile app development, delivering modern, responsive, and user-friendly solutions."
    )
    
    email = models.EmailField(default="dareadebayo42@example.com")
    phone = models.CharField(max_length=50, default="+234 (0) 907-776-8912")
    address = models.TextField(default="Osun State, Nigeria")

    logo = models.ImageField(upload_to="footer/", blank=True, null=True)

    facebook = models.URLField(blank=True, null=True, default="https://facebook.com")
    twitter = models.URLField(blank=True, null=True, default="https://x.com/damilare_d_cdr")
    youtube = models.URLField(blank=True, null=True, default="https://youtube.com")
    tiktok = models.URLField(blank=True, null=True, default="https://tiktok.com/")
    whatsapp = models.URLField(blank=True, null=True, default="https://wa.me/9078768912")

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

