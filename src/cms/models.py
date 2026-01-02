from django.utils import timezone

from django.db import models
from .enums import PromoType, BannerType, BannerThroughImageType, PageType


class Gallery(models.Model):
    image = models.ImageField(upload_to='gallery/')
    alt_text = models.CharField(max_length=120)


class SEO(models.Model):
    title = models.CharField(max_length=120)
    url = models.URLField()
    description = models.TextField()
    keywords = models.TextField()


class Movie(models.Model):
    title = models.CharField(max_length=120, default='default title')
    description = models.TextField(max_length=120, default='default description')
    main_photo = models.ImageField(upload_to='movie_photo/', null=True, blank=True)
    gallery = models.ManyToManyField('cms.Gallery', blank = True, related_name='movie')
    url_trailer = models.URLField()
    seo = models.ForeignKey('cms.SEO', on_delete=models.CASCADE)
    twoD = models.BooleanField(default=False)
    threeD = models.BooleanField(default=False)
    iMAX = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.title}'


class Hall(models.Model):
    name = models.CharField(max_length=120, default='default name')
    description = models.TextField(max_length=120, default='default description')
    hall_layout = models.ImageField(upload_to='hall_layout/')
    previu_banner = models.ImageField(upload_to='previu_banner/')
    gallery = models.ManyToManyField('cms.Gallery', blank=True, related_name='Hall')
    seo = models.ForeignKey('cms.SEO', on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f'{self.name}'


class Cinema(models.Model):
    name = models.CharField(max_length=120, default='default name')
    description = models.TextField(max_length=120, default='default description')
    condition = models.TextField(max_length=120, default='aboba')
    logo = models.ImageField(upload_to='cinema_logo/')
    photo_up_banner = models.ImageField(upload_to='photo_up_banner/')
    gallery = models.ManyToManyField('cms.Gallery', related_name='cinema')
    hall = models.ForeignKey('cms.Hall', on_delete=models.CASCADE, null=True, blank=True)
    seo = models.ForeignKey('cms.SEO', on_delete=models.CASCADE)


    def __str__(self):
        return f'{self.name}'


class BlockBanner(models.Model):
    image = models.ImageField(upload_to='block_banners/')
    url = models.URLField()
    text = models.TextField()

    def __str__(self):
        return f'{self.url}'

class Banner(models.Model):
    is_active = models.BooleanField(default=True)
    type_banner = models.CharField(
        max_length=2,
        choices=BannerType.choices,
        default=BannerType.MAIN_BANNER,
        blank=True,
        null=True
    )
    rotation = models.IntegerField(default=5)
    block_b = models.ManyToManyField('cms.BlockBanner', related_name='banner')

    def __str__(self):
        return f'{self.is_active} - {self.type_banner}'


class BannerThrough(models.Model):
    image = models.ImageField(upload_to='banner_through')
    type = models.CharField(
        max_length=2,
        choices=BannerThroughImageType.choices,
        default=BannerThroughImageType.PHOTO,
        blank=True,
        null=True
    )


class Page(models.Model):
    title = models.CharField(max_length=120)
    type = models.CharField(
        max_length=2,
        choices=PageType.choices,
        default=PageType.ABOUT_CINEMA,
        blank=True,
        null=True
    )
    description = models.TextField()
    image_gallery = models.ManyToManyField('cms.Gallery', related_name='page')
    image = models.ImageField(upload_to='page_gallery/', null=True, blank=True)
    seo = models.ForeignKey('cms.SEO', on_delete=models.CASCADE, related_name='pages')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True,verbose_name="Активна")

    def __str__(self):
        return f'{self.title}'


class Promo(models.Model):
    title = models.CharField(max_length=120, unique=True)
    type = models.CharField(
        max_length=1,
        choices=PromoType.choices,
        default=PromoType.NEWS,
        blank=True,
        null=True
    )
    url = models.URLField()
    body = models.TextField()
    data = models.DateTimeField(auto_now_add=True)
    main_image = models.ImageField(upload_to='promo_gallery/',  null=True, blank=True)
    image = models.ManyToManyField('cms.Gallery', related_name='promo')
    seo = models.ForeignKey('cms.SEO', on_delete=models.CASCADE, related_name='promos')


class ContactPageBlock(models.Model):
    cinema_name = models.CharField(max_length=120)
    address = models.CharField(max_length=120)
    geo = models.CharField(max_length=120)
    image = models.ImageField(upload_to='page_gallery')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.cinema_name} - {self.address}'


class ContactPage(models.Model):
    seo = models.ForeignKey('cms.SEO', on_delete=models.CASCADE)
    block_p = models.ManyToManyField('cms.ContactPageBlock', related_name='contact')


class HomePage(models.Model):
    phone_1 = models.TextField(max_length=120,)
    phone_2 = models.TextField(max_length=120,)
    is_active = models.BooleanField(default=True)
    seo_text = models.TextField(blank=True, null=True, verbose_name="SEO текст")
    seo = models.OneToOneField('cms.SEO', on_delete=models.CASCADE, related_name='homepage')