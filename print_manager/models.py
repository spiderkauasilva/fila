from django.db import models
from django.contrib.auth.models import User

class PrintRequest(models.Model):
    STATUS_CHOICES = [
        ('pending','Pendente'),
        ('approved','Aprovado'),
        ('rejected','Reprovado'),
        ('printing','Em Impressão'),
        ('finished','Finalizado'),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    whatsapp = models.CharField(max_length=40, blank=True)
    turma = models.CharField(max_length=80, blank=True)
    justification = models.TextField(help_text='Justifique: por que, disciplina, projeto', blank=True)
    filament_color = models.CharField(max_length=50, blank=True)
    details = models.TextField(blank=True, help_text='Tamanho, etapas, observações')
    file = models.FileField(upload_to='uploads/')
    file_type = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    coordinator_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # detectar tipo de arquivo pela extensão
        if self.file and not self.file_type:
            name = self.file.name.lower()
            if name.endswith('.stl'):
                self.file_type = 'stl'
            elif name.endswith('.obj'):
                self.file_type = 'obj'
            else:
                self.file_type = 'other'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.created_at:%Y-%m-%d} - {self.status}"
