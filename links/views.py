from django.http import JsonResponse, HttpResponse, HttpResponseNotFound
from django.views.decorators.csrf import csrf_exempt
from .models import ShortLink
import json

@csrf_exempt
def create_short_link(request):
    try:
        data = json.loads(request.body)
        original_url = data.get('url')
        
        if not original_url:
            return JsonResponse({'error': 'URL is required'}, status=400)
        
        short_link = ShortLink.objects.create(original_url=original_url)
        qr_path = short_link.generate_qr_code()
        
        return JsonResponse({
            'short_code': short_link.short_code,
            'original_url': short_link.original_url,
            'qr_code_path': qr_path,
            'short_url': f"/{short_link.short_code}"
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def redirect_short_link(request, short_code):
    try:
        short_link = ShortLink.objects.get(short_code=short_code)
        return HttpResponse(short_link.original_url, status=302)
    except ShortLink.DoesNotExist:
        return HttpResponseNotFound('Short link not found')

def get_qr_code(request, short_code):
    try:
        short_link = ShortLink.objects.get(short_code=short_code)
        qr_path = short_link.generate_qr_code()
        
        with open(qr_path, 'rb') as f:
            return HttpResponse(f.read(), content_type='image/png')
    except ShortLink.DoesNotExist:
        return HttpResponseNotFound('Short link not found')
    except FileNotFoundError:
        return HttpResponseNotFound('QR code not found')
