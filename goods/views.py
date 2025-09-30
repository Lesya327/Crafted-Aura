from multiprocessing import context
from django.shortcuts import render


def catalog(request):
    context = {
        "title": "Home - каталог",
        "goods": [
            {
                "image": "deps/images/goods/set of tea table and three chairs.jpg",
                "name": "Чайный столик и три стула",
                "description": "Комплект из трёх стульев и дизайнерский столик для гостинной комнаты.",
                "price": 15000.00,
            },
            {
                "image": "deps/images/goods/set of tea table and two chairs.jpg",
                "name": "Чайный столик и два стула",
                "description": "Набор из стола и двух стульев в минималистическом стиле.",
                "price": 9300.00,
            },
            {
                "image": "deps/images/goods/double bed.jpg",
                "name": "Двухспальная кровать",
                "description": "Кровать двухспальная с надголовником и вообще очень ортопедичная.",
                "price": 67000.00,
            },
            {
                "image": "deps/images/goods/kitchen table.jpg",
                "name": "Кухонный стол с раковиной",
                "description": "Кухонный стол для обеда с встроенной раковиной и стульями.",
                "price": 36500.00,
            },
            {
                "image": "deps/images/goods/kitchen table 2.jpg",
                "name": "Кухонный стол с встройкой",
                "description": "Кухонный стол со встроенной плитой и раковиной. Много полок и вообще красивый.",
                "price": 43000.00,
            },
            {
                "image": "deps/images/goods/corner sofa.jpg",
                "name": "Угловой диван для гостинной",
                "description": "Угловой диван, раскладывается в двухспальную кровать, для гостинной и приема гостей самое то!",
                "price": 61000.00,
            },
            {
                "image": "deps/images/goods/bedside table.jpg",
                "name": "Прикроватный столик",
                "description": "Прикроватный столик с двумя выдвижными ящиками (цветок не входит в комплект).",
                "price": 5500.00,
            },
            {
                "image": "deps/images/goods/sofa.jpg",
                "name": "Диван обыкновенный",
                "description": "Диван, он же софа обыкновенная, ничего примечательного для описания.",
                "price": 19000.00,
            },
            {
                "image": "deps/images/goods/office chair.jpg",
                "name": "Стул офисный",
                "description": "Описание товара, про то какой он классный, но это стул, что тут сказать...",
                "price": 3000.00,
            },
            {
                "image": "deps/images/goods/plants.jpg",
                "name": "Растение",
                "description": "Растение для украшения вашего интерьера подарит свежесть и безмятежность обстановке.",
                "price": 1000.00,
            },
            {
                "image": "deps/images/goods/flower.jpg",
                "name": "Цветок стилизированный",
                "description": "Дизайнерский цветок (возможно искусственный) для украшения интерьера.",
                "price": 1500.00,
            },
            {
                "image": "deps/images/goods/strange table.jpg",
                "name": "Прикроватный столик",
                "description": "Столик, довольно странный на вид, но подходит для размещения рядом с кроватью.",
                "price": 2500.00,
            },
        ],
    }
    return render(request, "goods/catalog.html", context)


def product(request):
    return render(request, "goods/product.html")
