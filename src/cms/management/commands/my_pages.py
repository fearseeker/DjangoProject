from django.core.management.base import BaseCommand
from django.db import transaction

from src.cms.models import (
    Page,
    ContactPage,
    ContactPageBlock,
    HomePage,
    SEO,
    PageType,
)


class Command(BaseCommand):
    help = "Создаёт 7 предзаполненных страниц "
    @transaction.atomic
    def handle(self, *args, **options):
        simple_pages = [
            {
                "title": "Кафе-бар",
                "description": "Добро пожаловать в бар или кафе",
                "type": PageType.KAFE_BAR,
                "seo": {
                    "url": "kafe-bar",
                    "title": "Кафе-бар — Кинотеатр",
                    "keywords": "кафе, бар, еда",
                    "description": "Кафе-бар в кинотеатре",
                }
            },
            {
                "title": "VIP-зал",
                "description": "Наслаждайтесь фильмами в роскошных VIP-креслах с персональным обслуживанием.",
                "type": PageType.VIP_HALL,
                "seo": {
                    "url": "vip-hall",
                    "title": "VIP-зал — Кинотеатр",
                    "keywords": "vip, зал, комфорт",
                    "description": "VIP-зал для особых гостей",
                }
            },
            {
                "title": "О кинотеатре",
                "description": "Мы работаем с 2010 года и предлагаем лучший сервис для наших зрителей.",
                "type": PageType.ABOUT_CINEMA,
                "seo": {
                    "url": "about",
                    "title": "О кинотеатре",
                    "keywords": "о нас, история, кинотеатр",
                    "description": "Информация о кинотеатре",
                }
            },
            {
                "title": "Реклама",
                "description": "Разместите рекламу в нашем кинотеатре и охватите тысячи зрителей.",
                "type": PageType.ADVERTISING,
                "seo": {
                    "url": "advertising",
                    "title": "Реклама — Кинотеатр",
                    "keywords": "реклама, размещение",
                    "description": "Реклама в кинотеатре",
                }
            },
            {
                "title": "Детская комната",
                "description": "Безопасное и весёлое пространство для детей с аниматорами и играми.",
                "type": PageType.CHILD_ROOM,
                "seo": {
                    "url": "kids-room",
                    "title": "Детская комната — Кинотеатр",
                    "keywords": "дети, игры, аниматоры",
                    "description": "Детская комната в кинотеатре",
                }
            },
        ]

        for page_data in simple_pages:
            page_type = page_data["type"]
            if Page.objects.filter(type=page_type).exists():
                self.stdout.write(self.style.WARNING(f"Страница с type={page_type} уже существует — пропускаю"))
                continue

            seo_data = page_data.pop("seo")
            seo_obj, _ = SEO.objects.get_or_create(
                url=seo_data["url"],
                defaults={
                    "title": seo_data.get("title", ""),
                    "keywords": seo_data.get("keywords", ""),
                    "description": seo_data.get("description", ""),
                }
            )
            page_obj = Page.objects.create(
                type=page_type,
                title=page_data.get("title", ""),
                description=page_data.get("description", ""),
                seo=seo_obj,
            )
            self.stdout.write(self.style.SUCCESS(f"✓ Создана страница: {page_obj.title} (type={page_obj.type})"))

        if Page.objects.filter(type=PageType.CONTACT_PAGE).exists():
            self.stdout.write(
                self.style.WARNING("Page type=CONTACT_PAGE уже существует — пропускаю создание контактов и блоков"))
        else:
            contact_seo, _ = SEO.objects.get_or_create(
                url="contacts",
                defaults={
                    "title": "Контакты — Кинотеатр",
                    "keywords": "контакты, адреса, кинотеатры",
                    "description": "Контактная информация и адреса кинотеатров",
                }
            )
            Page.objects.create(
                type=PageType.CONTACT_PAGE,
                title="Контакты",
                description="Наши кинотеатры в вашем городе",
                seo=contact_seo,
            )
            self.stdout.write(self.style.SUCCESS("✓ Page объект для Контактов создан"))

            contact_page, _ = ContactPage.objects.get_or_create(seo=contact_seo)
            default_cinemas = [
                {
                    "cinema_name": "Кинотеатр «Золотой Дюк»",
                    "address": "Одесса, проспект Академика Глушко, 11к",
                    "geo": "46.4825,30.7233",
                    "is_active": True,
                },
                {
                    "cinema_name": "Кинотеатр «Планета Кино»",
                    "address": "Одесса, ул. Маршала Малиновского",
                    "geo": "46.4900,30.7400",
                    "is_active": True,
                },
            ]

            added = 0
            for cinema_data in default_cinemas:
                block = ContactPageBlock.objects.filter(
                    cinema_name=cinema_data["cinema_name"],
                    address=cinema_data["address"],
                ).first()
                if not block:
                    block = ContactPageBlock.objects.create(**cinema_data)
                    self.stdout.write(self.style.SUCCESS(f"✓ Создан блок кинотеатра: {block.cinema_name}"))
                    added += 1
                if not contact_page.block_p.filter(pk=block.pk).exists():
                    contact_page.block_p.add(block)

            self.stdout.write(self.style.SUCCESS(
                f"Контакты: привязано кинотеатров: {contact_page.block_p.count()} (добавлено новых: {added})"))

        if HomePage.objects.exists() or Page.objects.filter(type=PageType.MAIN_PAGE).exists():
            self.stdout.write(self.style.WARNING(
                "HomePage или Page type=MAIN_PAGE уже существуют — пропускаю создание главной страницы"))
        else:
            home_seo, _ = SEO.objects.get_or_create(
                url="home",
                defaults={
                    "title": "Главная — Кинотеатр",
                    "keywords": "кинотеатр, фильмы, сеансы",
                    "description": "Главная страница кинотеатра с телефонами и SEO-текстом",
                }
            )
            HomePage.objects.create(
                seo=home_seo,
                phone_1="+38 (048) 777-85-98",
                phone_2="+38 (048) 777-85-99",
                seo_text="Добро пожаловать в наш кинотеатр! Здесь вы найдете лучшие фильмы, удобное расписание и отличный сервис.",
                is_active=True,
            )
            self.stdout.write(self.style.SUCCESS("✓ HomePage создан"))

            Page.objects.create(
                type=PageType.MAIN_PAGE,
                title="Главная страница",
                description="Главная страница кинотеатра",
                seo=home_seo,
            )
            self.stdout.write(self.style.SUCCESS("✓ Main Page создан"))

        self.stdout.write(self.style.SUCCESS("Готово."))