from django.db import models
import secrets
import qrcode
import os

class ShortLink(models.Model):
    original_url = models.URLField(max_length=2000)
    short_code = models.CharField(max_length=10, unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if not self.short_code:
            self.short_code = self.generate_short_code()
        super().save(*args, **kwargs)
    
    @staticmethod
    def generate_short_code():
        return secrets.token_urlsafe(6)[:8]
    
    def generate_qr_code(self):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(self.original_url)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        media_dir = 'media/qr_codes'
        os.makedirs(media_dir, exist_ok=True)
        
        qr_path = os.path.join(media_dir, f'{self.short_code}.png')
        img.save(qr_path)
        
        return qr_path
