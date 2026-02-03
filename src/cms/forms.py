from django import forms
from django.forms import modelformset_factory, inlineformset_factory

from .enums import BannerModeType
from .models import Promo, Gallery, SEO, Page, ContactPageBlock, HomePage, Hall, Cinema, Movie, TopBanner, \
    BackgroundBanner, StockBanner, BannerSlide


class SEOForm(forms.ModelForm):
    class Meta:
        model = SEO
        fields = ['url', 'title', 'keywords', 'description']
        widgets = {
            'url': forms.URLInput(attrs={'class': 'form-control','placeholder': 'URL'}),
            'title': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Title'}),
            'keywords': forms.TextInput(attrs={'class': 'form-control','placeholder': 'Keywords'}),
            'description': forms.Textarea(attrs={'class': 'form-control','placeholder': 'Description', 'rows': 3}),
        }

class GalleryForm(forms.ModelForm):
    class Meta:
        model = Gallery
        fields = ['image']


class PromoForm(forms.ModelForm):
    class Meta:
        model = Promo
        fields = ['title', 'body', 'url', 'main_image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название'
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Текст'
            }),
            'url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://www.youtube.com/watch?v=...'
            }),
            'main_image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }
        labels = {
            'title': 'Название',
            'body': 'Описание',
            'url': 'Ссылка на видео',
            'main_image': 'Главная картинка',
        }

GalleryFormSet = modelformset_factory(
    Gallery,
    fields=('image',),
    extra=1,
    can_delete=True,
    widgets={
        'image': forms.ClearableFileInput(attrs={
            'class': 'form-control gallery-input',
            'accept': 'image/*',
        }),
    }
)

class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = ['title', 'description', 'image', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Текст'}),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'image': 'Главное изображение',
        }

PageGalleryFormSet = modelformset_factory(
    Gallery,
    fields=('image',),
    extra=1,
    can_delete=True,
    widgets={
        'image': forms.ClearableFileInput(attrs={
            'class': 'form-control gallery-input',
            'accept': 'image/*',
        }),
    }
)

class ContactPageBlockForm(forms.ModelForm):
    class Meta:
        model = ContactPageBlock
        fields = ['cinema_name', 'address', 'geo', 'image', 'is_active']

    def clean(self):
        cleaned = super().clean()
        if not self.instance.pk:
            name = cleaned.get('cinema_name')
            address = cleaned.get('address')
            geo = cleaned.get('geo')
            image = cleaned.get('image')
            if not (name or address or geo or image):
                raise forms.ValidationError("Пустая форма")
        return cleaned

ContactBlockFormSet = modelformset_factory(
    ContactPageBlock,
    form=ContactPageBlockForm,
    extra=1,
    can_delete=True,
)

class MainPage(forms.ModelForm):
    class Meta:
        model = HomePage
        fields = ['phone_1', 'phone_2', 'is_active', 'seo_text']
        widgets = {
            'phone_1': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Номер 1'}),
            'phone_2': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Номер 2'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'seo_text': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'SEO Текст'}),
        }

class HallPage(forms.ModelForm):
    class Meta:
        model = Hall
        fields = ['name', 'description', 'hall_layout', 'previu_banner']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Номер зала'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Описание зала'}),
            'hall_layout': forms.ClearableFileInput(attrs={ 'class': 'form-control gallery-input', 'accept': 'image/*',}),
            'previu_banner': forms.ClearableFileInput(attrs={'class': 'form-control gallery-input', 'accept': 'image/*', }),
        }
        labels = {
            'name': 'Название зала',
            'description': 'Описание зала',
            'hall_layout': 'Схема зала ',
            'previu_banner': 'Верхний баннер',
        }

HallPageFormSet = modelformset_factory(
    Gallery,
    fields=('image',),
    extra=1,
    can_delete=True,
    widgets={
        'image': forms.ClearableFileInput(attrs={
            'class': 'form-control gallery-input',
            'accept': 'image/*',
        }),
    }
)

HallInlineFormSet = inlineformset_factory(
    Cinema, Hall, form=HallPage, extra=1, can_delete=True,
    min_num=0, validate_min=False
)


class CinemaPage(forms.ModelForm):
    class Meta:
        model = Cinema
        fields = ['name', 'description', 'condition', 'logo', 'photo_up_banner']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название кинотеатра'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Текст'}),
            'condition': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Текст'}),
            'logo': forms.ClearableFileInput(attrs={ 'class': 'form-control gallery-input', 'accept': 'image/*',}),
            'photo_up_banner': forms.ClearableFileInput(attrs={ 'class': 'form-control gallery-input', 'accept': 'image/*',}),
        }
        labels = {
            'name': 'Название кинотеатра',
            'description': "Описание",
            'condition': 'Условие',
            'logo': "Логотип",
            'photo_up_banner': 'Фото верхнего беннера',
        }

CinemaPageFormSet = modelformset_factory(
    Gallery,
    fields=('image',),
    extra=1,
    can_delete=True,
    widgets={
        'image': forms.ClearableFileInput(attrs={
            'class': 'form-control gallery-input',
            'accept': 'image/*',
        }),
    }
)

class MoviePage(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'main_photo', 'url_trailer', 'threeD', 'twoD', 'iMAX']
        widgets = {'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название фильма'}),
                   'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Описание'}),
                   'main_photo': forms.ClearableFileInput(attrs={ 'class': 'form-control gallery-input', 'accept': 'image/*',}),
                   'url_trailer': forms.URLInput(attrs={'class': 'form-control gallery-input'}),
                   'threeD': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
                   'twoD': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
                   'iMAX': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
                   }

MoviePageFormSet = modelformset_factory(
    Gallery,
    fields=('image',),
    extra=1,
    can_delete=True,
    widgets={
            'image': forms.ClearableFileInput(attrs={
            'class': 'form-control gallery-input',
            'accept': 'image/*',
        }),
    }
)


class TopBannerForm(forms.ModelForm):
    class Meta:
        model = TopBanner
        fields = ['image', 'url', 'text']
        widgets = {'text': forms.TextInput(attrs={'placeholder': 'Текст баннера'}),
                   'url': forms.URLInput(attrs={'class': 'form-control gallery-input'}),
                   'image': forms.FileInput(attrs={'class': 'form-control gallery-input'}),}

TopBannerFormSet = modelformset_factory(
    TopBanner,
    form=TopBannerForm,
    extra=0,
    max_num=5,
    can_delete=True,
)

class StockBannerForm(forms.ModelForm):
    class Meta:
        model = StockBanner
        fields = ['image', 'url']
        widgets = {'url': forms.URLInput(attrs={'class': 'form-control gallery-input'}),
                   'image': forms.FileInput(attrs={'class': 'form-control gallery-input'}),}

StockBannerFormSet = modelformset_factory(
    StockBanner,
    form=StockBannerForm,
    extra=0,
    max_num=5,
    can_delete=True,             
)


class BackgroundBannerForm(forms.ModelForm):
    mode = forms.ChoiceField(
        choices=BannerModeType.choices,
        widget=forms.RadioSelect
    )

    class Meta:
        model = BackgroundBanner
        fields = ('image', 'color_hex', 'mode', 'is_active')

    def clean_color_hex(self):
        color = self.cleaned_data.get('color_hex')
        if color:
            if not color.startswith('#') or len(color) != 7:
                raise forms.ValidationError("Цвет должен быть в формате #ffffff")
        return color