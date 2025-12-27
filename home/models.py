from django.db import models
from django_ckeditor_5.fields import CKEditor5Field

# Create your models here.
class News(models.Model):
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    title = models.CharField(max_length=200)
    body = CKEditor5Field('Text', config_name='extends')
    published_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Profile(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=1000)

class SchoolProfile(models.Model):
    profile = models.ForeignKey(Profile, related_name='school_profile', on_delete=models.CASCADE)
    attributes = models.CharField(max_length=100)
    values = models.CharField(max_length=100)

class VisiMisi(models.Model):
    visi = models.CharField(max_length=500)
    misi = models.CharField(max_length=500)

class Tujuan(models.Model):
    visimisi = models.ForeignKey(VisiMisi, related_name='tujuan', on_delete=models.CASCADE)
    tujuan = models.CharField(max_length=500)

class Structure(models.Model):
    title = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='structure_photos/', blank=True, null=True)

class Guru(models.Model):
    structure = models.ForeignKey(Structure, related_name='guru', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='guru_photos/', blank=True, null=True)

class Program(models.Model):
    name = models.CharField(default="Program Page", editable=False, max_length=100)

    def save(self, *args, **kwargs):
        self.pk = 1  # singleton
        super().save(*args, **kwargs)

    def __str__(self):
        return "Program Page"

class KelompokBermain(models.Model):
    program = models.OneToOneField(Program, on_delete=models.CASCADE, related_name="kb")
    title = models.CharField(default='Kelompok Bermain',editable=False, max_length=100)
    description = models.TextField()
    schedule = models.CharField(max_length=200, blank=True, null=True)

class TamanKanakKanak(models.Model):
    program = models.OneToOneField(Program, on_delete=models.CASCADE, related_name="tk")
    title = models.CharField(default='Taman Kanak Kanak',editable=False, max_length=100)
    description = models.TextField()
    schedule = models.CharField(max_length=200, blank=True, null=True)

class TempatPenitipanAnak(models.Model):
    program = models.OneToOneField(Program, on_delete=models.CASCADE, related_name="tpa")
    title = models.CharField(default='Tempat Penitipan Anak',editable=False, max_length=100)
    description = models.TextField()
    schedule = models.CharField(max_length=200, blank=True, null=True)

class Gallery(models.Model):
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    caption = models.CharField(max_length=255, blank=True)

class Admission(models.Model):
    # This model acts only as a parent for related fields and does not store any data itself.
    pass

class ProgramActivity(models.Model):
    program = models.ForeignKey(Program, on_delete=models.CASCADE, related_name="activities")
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='program_activities/', blank=True, null=True)
    group = models.IntegerField(default=1)  # For grouping cards per slide

    def __str__(self):
        return self.title

class Persyaratan(models.Model):
    admission = models.ForeignKey(Admission, related_name='persyaratan', on_delete=models.CASCADE)
    text = models.CharField(max_length=255)

    def __str__(self):
        return self.text

class AlurPendaftaran(models.Model):
    admission = models.ForeignKey(Admission, related_name='alur_pendaftaran', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='alur_pendaftaran/')

    def __str__(self):
        return f"Alur for Admission {self.admission.id}"

class RincianBiaya(models.Model):
    admission = models.ForeignKey(Admission, related_name='rincian_biaya', on_delete=models.CASCADE)
    jenis_biaya = models.CharField(max_length=100)
    rincian_biaya = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.jenis_biaya}: {self.rincian_biaya}"

class FileDownload(models.Model):
    admission = models.ForeignKey(Admission, related_name='file_downloads', on_delete=models.CASCADE)
    file = models.FileField(upload_to='admission_files/')
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.file.name