from django.contrib import admin
# from home.models import Profile, VisiMisi, Structure, Program, Gallery, Admission, News, ProgramActivity, Persyaratan, AlurPendaftaran, RincianBiaya, FileDownload
from home import models

class SingletonAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Only allow adding if there are no objects yet
        return not self.model.objects.exists()

# For models where you want to allow multiple rows:
admin.site.register(models.Gallery)
admin.site.register(models.News)

class GuruInline(admin.TabularInline):
    model = models.Guru
    extra = 1

@admin.register(models.Structure)
class StructureAdmin(SingletonAdmin):
    inlines = [GuruInline]
    list_display = ('title', 'photo')
    search_fields = ('title',)

class SchoolProfileInline(admin.TabularInline):
    model = models.SchoolProfile
    extra = 1

@admin.register(models.Profile)
class ProfileAdmin(SingletonAdmin):
    inlines = [SchoolProfileInline]
    list_display = ('title','description')
    search_fields = ('title',)

class TujuanInline(admin.TabularInline):
    model = models.Tujuan
    extra = 1

@admin.register(models.VisiMisi)
class VisiMisiAdmin(SingletonAdmin):
    inlines = [TujuanInline]
    list_display = ('visi', 'misi')
    search_fields = ('visi', 'misi')

class KelompokBermainInline(admin.StackedInline):
    model = models.KelompokBermain
    max_num = 1
    extra = 0

class TamanKanakKanakInline(admin.StackedInline):
    model = models.TamanKanakKanak
    max_num = 1
    extra = 0

class TempatPenitipanAnakInline(admin.StackedInline):
    model = models.TempatPenitipanAnak
    max_num = 1
    extra = 0

class ProgramActivityInline(admin.TabularInline):
    model = models.ProgramActivity
    extra = 1

@admin.register(models.Program)
class ProgramAdmin(SingletonAdmin):
    inlines = [KelompokBermainInline, TamanKanakKanakInline, TempatPenitipanAnakInline, ProgramActivityInline]

class PersyaratanInline(admin.TabularInline):
    model = models.Persyaratan
    extra = 1

class AlurPendaftaranInline(admin.TabularInline):
    model = models.AlurPendaftaran
    extra = 0

    def has_add_permission(self, request, obj):
        if obj and self.model.objects.filter(admission=obj).count() >= 1:
            return False
        return super().has_add_permission(request, obj)

class RincianBiayaInline(admin.TabularInline):
    model = models.RincianBiaya
    extra = 1

class FileDownloadInline(admin.TabularInline):
    model = models.FileDownload
    extra = 1

@admin.register(models.Admission)
class AdmissionAdmin(SingletonAdmin):
    inlines = [PersyaratanInline, AlurPendaftaranInline, RincianBiayaInline, FileDownloadInline]