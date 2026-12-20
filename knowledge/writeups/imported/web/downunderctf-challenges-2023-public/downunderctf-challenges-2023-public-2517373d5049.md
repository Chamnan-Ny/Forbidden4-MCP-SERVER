# secureblog

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84DE2D815CC8192C`
> Repository: downunderctf/Challenges_2023_Public
> Original path: web/secureblog/README.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/secureblog/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

secure blog ============ Category: web Difficulty: medium Author: ghostccamm Files: secureblog.zip Ports Open: 80 Jeff hates frontend web development, but made a sick REST API using Django for his new *secure blog*. Can you hack into the admin portal and grab the flag?

## Concept

secure blog ============ Category: web Difficulty: medium Author: ghostccamm Files: secureblog.zip Ports Open: 80 Jeff hates frontend web development, but made a sick REST API using Django for his new *secure blog*. Can you hack into the admin portal and grab the flag?

## Objective

Reproduce the documented solution for secureblog and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1: Compromising Django administrator account
- Part 1: Compromising Django administrator account (command 2)
- Part 1: Compromising Django administrator account (command 3)
- Part 2: Bypassing Nginx `/admin` Block by Exploiting Insecure Regex

## Tools

python, file, hashcat

## Phases

### analysis: Part 1: Compromising Django administrator account

Viewing the available articles on /api//articles, we can see there is a Django administrator account named jeff that we should try to compromise. In the provided source code, students will see that the Article model has a relational mapping to a Django user account for the created_by field. Below is the code for the view that query article objects. Of particular interest is Article.objects.filter(request.data), that directly inserts the user's input into the filter statement. Django's Object Rel

```python
from django.db import models
from django.contrib.auth.models import User

class Article(models.Model):
    """
        Test Article model
    """
    title = models.CharField(max_length=255)
    body = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"{self.title}-{self.created_by.username}"
    
    class Meta:
        ordering = ["title"]
```

**Expected:** shown in the following GIF.

### analysis: Part 1: Compromising Django administrator account (command 2)

Viewing the available articles on /api//articles, we can see there is a Django administrator account named jeff that we should try to compromise. In the provided source code, students will see that the Article model has a relational mapping to a Django user account for the created_by field. Below is the code for the view that query article objects. Of particular interest is Article.objects.filter(request.data), that directly inserts the user's input into the filter statement. Django's Object Rel

```python
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from app.models import Article
from app.serializers import ArticleSerializer

class ArticleView(APIView):
    """
        View for Articles
    """

    def get(self, request: Request, format=None):
        """
            Just return all articles
        """
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)
    
    def post(self, request: Request, format=None):
        """
            Query articles
        """
        articles = Article.objects.filter(**request.data)
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)
```

**Expected:** shown in the following GIF.

### analysis: Part 1: Compromising Django administrator account (command 3)

Viewing the available articles on /api//articles, we can see there is a Django administrator account named jeff that we should try to compromise. In the provided source code, students will see that the Article model has a relational mapping to a Django user account for the created_by field. Below is the code for the view that query article objects. Of particular interest is Article.objects.filter(request.data), that directly inserts the user's input into the filter statement. Django's Object Rel

Documented artifact:
{
    "created_by__password__startswith": "pbkdf2"
}

**Expected:** shown in the following GIF.

### exploitation: Part 2: Bypassing Nginx `/admin` Block by Exploiting Insecure Regex

Below is the Nginx configuration file that is provided with the source code. Explaining in english, the location block will reverse proxy all requests to the Django web application that start with either /api or /admin. If the URI path starts with /admin, then it will deny all requests except from 127.0.0.1. However, if we check the URL route configuration for the django web application in djangoapp/secureblog/urls.py we can see that re_path is used instead of path for matching URL paths on Djan

Documented artifact:
server {
    listen 80 default_server;
    listen [::]:80 default_server;

    location / {
        index index.html;
        root /var/www/html;
    }

    # I think I did this correctly... had some issues with Django but fixed it now
    location ~ ^/(api|admin) {
        # Make sure no one else can access /admin besides myself
        location ~ ^/admin {
            allow 127.0.0.1;
            deny all;
        }
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host 127.0.0.1:8000;
        proxy_set_header Origin http://127.0.0.1:8000;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}

**Expected:** shown below.

### exploitation: Part 2: Bypassing Nginx `/admin` Block by Exploiting Insecure Regex (command 2)

Below is the Nginx configuration file that is provided with the source code. Explaining in english, the location block will reverse proxy all requests to the Django web application that start with either /api or /admin. If the URI path starts with /admin, then it will deny all requests except from 127.0.0.1. However, if we check the URL route configuration for the django web application in djangoapp/secureblog/urls.py we can see that re_path is used instead of path for matching URL paths on Djan

```py
from django.contrib import admin
from django.urls import re_path
from app.views import ArticleView

# Had some weird issues when combined with NGINX reverse proxy earlier so using re_path instead of path
urlpatterns = [
    re_path('admin/', admin.site.urls),
    re_path('api/articles/', ArticleView.as_view()),
]
```

**Expected:** shown below.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `web/secureblog/README.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/secureblog/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
