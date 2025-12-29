from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.conf import settings
import stripe
from .models import Item

# Настраиваем Stripe API ключ
stripe.api_key = settings.STRIPE_SECRET_KEY


def buy_item(request, id):
    """
    API endpoint для получения Stripe Session Id для оплаты товара.
    GET /buy/{id}
    """
    # Проверяем, что Stripe ключи настроены
    if not settings.STRIPE_SECRET_KEY:
        return JsonResponse({'error': 'STRIPE_SECRET_KEY не настроен'}, status=500)
    
    # Получаем товар по id или возвращаем 404
    item = get_object_or_404(Item, pk=id)
    
    # Проверяем, что цена валидна
    if not item.price or item.price <= 0:
        return JsonResponse({'error': 'Цена товара должна быть больше нуля'}, status=400)
    
    # Создаем Stripe Checkout Session
    try:
        # Конвертируем цену в центы (Stripe использует центы)
        price_in_cents = int(float(item.price) * 100)
        
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',  # Пока используем USD, потом добавим мультивалютность
                    'product_data': {
                        'name': item.name,
                        'description': item.description or '',
                    },
                    'unit_amount': price_in_cents,
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.build_absolute_uri('/success/') + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=request.build_absolute_uri('/cancel/'),
        )
        
        # Возвращаем session_id в JSON формате
        return JsonResponse({'sessionId': session.id})
    
    except stripe.error.StripeError as e:
        # Обработка ошибок Stripe
        import traceback
        print(f"Stripe Error: {e}")
        print(traceback.format_exc())
        return JsonResponse({'error': str(e)}, status=400)
    except Exception as e:
        # Обработка других ошибок
        import traceback
        print(f"General Error: {e}")
        print(traceback.format_exc())
        return JsonResponse({'error': f'Внутренняя ошибка сервера: {str(e)}'}, status=500)


def item_detail(request, id):
    """
    API endpoint для получения HTML страницы с информацией о товаре.
    GET /item/{id}
    """
    # Получаем товар по id или возвращаем 404
    item = get_object_or_404(Item, pk=id)
    
    # Рендерим HTML шаблон с информацией о товаре
    return render(request, 'item_detail.html', {
        'item': item,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
    })


def success(request):
    """Страница успешной оплаты"""
    return render(request, 'success.html')


def cancel(request):
    """Страница отмены оплаты"""
    return render(request, 'cancel.html')


def home(request):
    """Главная страница со списком товаров"""
    items = Item.objects.all()
    return render(request, 'home.html', {'items': items})
