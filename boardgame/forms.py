
from django import forms


class GameEventForm(forms.Form):
    title = forms.CharField(
        label='活動名',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '例：カタン島ボードゲーム会'
        })
    )

    game_name = forms.CharField(
        label='ボードゲーム名',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '例：カタン島'
        })
    )

    description = forms.CharField(
        label='イベントの説明',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 3,
            'placeholder': 'イベントの内容を入力してください'
        })
    )

    location = forms.CharField(
        label='開催場所',
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '例：金沢市内'
        })
    )

    postal_code = forms.CharField(
        label='郵便番号',
        max_length=10,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '例：920-1154'
        })
    )

    first_date = forms.DateField(
        label='開催候補日①（必須）',
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )

    second_date = forms.DateField(
        label='開催候補日②（任意）',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )

    third_date = forms.DateField(
        label='開催候補日③（任意）',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control'
        })
    )
