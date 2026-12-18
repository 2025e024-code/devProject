
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # SNSをトップページにする
    path('', include('sns.urls')),

    # ログイン
    path('accounts/', include('django.contrib.auth.urls')),

    # ボードゲーム予約アプリ
    path('boardgame/', include('boardgame.urls')),
]

