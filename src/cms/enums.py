from django.db import models

class PromoType(models.TextChoices):
    NEWS = 'N', 'News'
    STOCK = 'S', 'Stock'


class BannerType(models.TextChoices):
    MAIN_BANNER = 'MB', 'MainBanner'
    PROMO_BANNER = 'PB', 'PromoBanner'


class BannerThroughImageType(models.TextChoices):
    BACKGROUND = 'BG', 'background'
    PHOTO = 'P', 'Photo'

class PageType(models.TextChoices):
    ABOUT_CINEMA = 'C', 'About_Cinema'
    KAFE_BAR = 'KB', 'Kafe_bar'
    VIP_HALL = 'VH', 'Vip_hall'
    ADVERTISING = 'AD', 'Advertising'
    CHILD_ROOM = 'CR', 'Child_Room'
    CONTACT_PAGE = 'CP', 'Contact_Page'
    MAIN_PAGE = 'MP', 'Main_Page'
    USER_PAGE = 'UP', 'User_Page'

class BannerModeType(models.TextChoices):
    IMAGE ='I', 'Image'
    COLOR ='C', 'Color'