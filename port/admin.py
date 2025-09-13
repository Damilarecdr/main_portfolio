from django.contrib import admin
from django.contrib.admin import AdminSite
from .models import (
    Navbar,
    HeroSection,
    Statistic,
    AboutSection,
    Skills,
    Projects,
    ProjectPhoto,
    Testimonial,
    VisionMission,
    CTASection,
    CTAFeature,
    Blog,
    Footer,
)
from ckeditor_uploader.widgets import CKEditorUploadingWidget


# ✅ Custom AdminSite
class MyAdminSite(AdminSite):
    site_header = "My Portfolio Admin"
    site_title = "My Admin"
    index_title = "Welcome to My Custom Admin Panel"

my_admin_site = MyAdminSite(name="my_admin_site")

# ----- Register Models with Custom Admin Site -----

@admin.register(Navbar, site=my_admin_site)
class NavbarAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(HeroSection, site=my_admin_site)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "job", "title_sub")
    search_fields = ("first_name", "last_name", "job", "title_sub")


@admin.register(Statistic, site=my_admin_site)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ("number", "description")
    search_fields = ("description",)


@admin.register(AboutSection, site=my_admin_site)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ("head", "sub_head")
    search_fields = ("head", "sub_head")


@admin.register(Skills, site=my_admin_site)
class SkillsAdmin(admin.ModelAdmin):
    list_display = ("title", "color_from", "color_to")
    search_fields = ("title", "description")






class ProjectPhotoInline(admin.TabularInline):
    model = ProjectPhoto
    extra = 1

@admin.register(Projects, site=my_admin_site)
class ProjectsAdmin(admin.ModelAdmin):
    summernote_fields = ("description") 
    list_display = ("name", "url", "url_2")
    inlines = [ProjectPhotoInline]



@admin.register(ProjectPhoto, site=my_admin_site)
class ProjectPhotoAdmin(admin.ModelAdmin):
    list_display = ("project", "caption")


@admin.register(Testimonial, site=my_admin_site)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "rating")
    search_fields = ("name", "company", "content")


@admin.register(VisionMission, site=my_admin_site)
class VisionMissionAdmin(admin.ModelAdmin):
    list_display = ("vision_title", "mission_title")


@admin.register(CTASection, site=my_admin_site)
class CTASectionAdmin(admin.ModelAdmin):
    list_display = ("badge_text", "heading_main", "heading_gradient", "button_text")
    search_fields = ("heading_main", "heading_gradient")


@admin.register(CTAFeature, site=my_admin_site)
class CTAFeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "order")
    search_fields = ("title", "description")
    ordering = ("order",)


@admin.register(Blog, site=my_admin_site)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title", "content")


@admin.register(Footer, site=my_admin_site)
class FooterAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "updated_at")
    search_fields = ("name", "email", "phone")
