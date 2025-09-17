Alright, let's solve this problem step by step. We'll start from the very beginning—creating the project and app—and then build the models, serializers, and views to solve the given tasks.

### Step 1: Project & App Setup

First, let's create a new Django project and a new app for our blog.

```bash
# Create a new Django project
django-admin startproject myblog_api

# Navigate into the project directory
cd myblog_api

# Create a new Django app
python manage.py startapp blog
```

Now, add the new app and Django REST Framework to your `INSTALLED_APPS` in `myblog_api/settings.py`.

```python
# myblog_api/settings.py

INSTALLED_APPS = [
    # ... other apps
    'rest_framework',
    'blog',
]
```

-----

### Step 2: Model Creation

We need to define the `Post` and `Comment` models in `blog/models.py`. The key part here is the `ForeignKey` relationship from `Comment` to `Post`.

```python
# blog/models.py

from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE)
    author = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.author} on {self.post.title}'
```

After defining the models, run the migrations.

```bash
python manage.py makemigrations
python manage.py migrate
```

-----

### Step 3: Serializer for Nested & Related Data

This is the core of the problem. We need two serializers: one for `Comment` and one for `Post`.

#### Task 1: Create a Nested Serializer

To show all comments when a user retrieves a single post, we use a **nested serializer**. This means we'll define a `CommentSerializer` and then embed it within the `PostSerializer`.

```python
# blog/serializers.py

from rest_framework import serializers
from .models import Post, Comment

# A simple serializer for the Comment model
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author', 'text', 'created_at']

# The nested serializer for the Post model
class PostSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'created_at', 'comments']
```

Here, `comments = CommentSerializer(many=True, read_only=True)` is the key. `many=True` tells the serializer that this field represents a collection of `Comment` objects, and `read_only=True` ensures that we don't accidentally try to create or update comments via the post endpoint.

#### Task 2: Write a Serializer for Creating a New Comment

For creating a new comment for a specific post, we'll use a `CommentSerializer` that includes the `post` field. The `post` field will be a `ForeignKey` relationship, which DRF automatically handles using `PrimaryKeyRelatedField`.

```python
# blog/serializers.py (Continued)

class CommentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['author', 'text', 'post']
```

**Important:** A user will send the `post_id` in the request body, and this serializer will handle the validation and saving.

-----

### Step 4: Views and URLs

Now let's create the API views using `ModelViewSet` which simplifies CRUD operations.

```python
# blog/views.py

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer, CommentCreateSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly] # Example: only authenticated users can create/update posts

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    
    # We'll use a different serializer for create and list/retrieve actions
    def get_serializer_class(self):
        if self.action == 'create':
            return CommentCreateSerializer
        return CommentSerializer
```

The `get_serializer_class` method in `CommentViewSet` is a clean way to use different serializers for different actions. The `create` action will use `CommentCreateSerializer`, and all other actions (like `list` and `retrieve`) will use the simpler `CommentSerializer`.

Finally, wire up the URLs in `myblog_api/urls.py` and `blog/urls.py`.

```python
# myblog_api/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('blog.urls')),
]
```

```python
# blog/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet

router = DefaultRouter()
router.register(r'posts', PostViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
```

### Explanation of the `post` Relationship in `CommentSerializer`

#### Task 3: Handle the `post` relationship to ensure data integrity.

This is a great interview question. The key is understanding how DRF handles `ForeignKey` fields in serializers.

1.  **Automatic Handling:** When you use a `ModelSerializer` with a `ForeignKey` field (like `post` in our `Comment` model), DRF automatically uses a `PrimaryKeyRelatedField`. This means it expects the primary key (the `id`) of the related object in the incoming data.

2.  **Data Integrity Check:** When a user submits a `POST` request to create a new comment, they will send the `post` ID in the request body (e.g., `{"text": "Great post!", "author": "John", "post": 1}`). The `CommentCreateSerializer` will automatically validate two things:

      * **Is the `post` field present?** If it's a required field, the serializer will check for its existence.
      * **Does the `post` ID exist in the database?** The `PrimaryKeyRelatedField` will perform a lookup on the `Post` model. If a post with that ID does not exist, the serializer will raise a `ValidationError`, preventing a comment from being created with an invalid `post_id`.

**Sample Interview Answer:**
"To handle the `post` relationship in the `CommentSerializer` and ensure data integrity, I would define the `post` field in the serializer's `Meta` class. Django REST Framework's `ModelSerializer` will automatically treat this `ForeignKey` field as a `PrimaryKeyRelatedField`. This is excellent for data integrity because it means the serializer will expect the primary key (the ID) of the `Post` in the request body. When the serializer's `is_valid()` method is called, it will automatically perform a lookup in the database to confirm that a post with that specific ID exists. If the post does not exist, it will immediately raise a `ValidationError` with a clear error message, preventing the creation of a 'dangling' comment that isn't linked to a valid post. This built-in validation is the most reliable way to ensure the relationship is always valid before saving to the database."


Agar interview mein aapse yeh sawal pucha jaye, toh aapka jawab yeh hona chahiye:

"Django REST Framework (DRF) authentication ke liye obtain_auth_token naam ka ek built-in view provide karta hai. Is view ko views.py mein code karne ki zaroorat nahi hai. Hum bas isko urls.py file mein import karke ek URL ke saath link karte hain. Jab user is URL par username aur password ke saath POST request karta hai, toh DRF automatic user ko validate karta hai aur ek unique token return karta hai.


uestion: "Why can't I use PATCH or PUT to update nested data by default in DRF?"

Answer: "By default, DRF's ModelSerializer does not handle nested writes for updates. The default update method knows how to save a top-level model instance but not how to iterate over related nested data and save it. To enable this, you must explicitly override the serializer's update method. You have to write custom logic to handle the related data, which includes creating, updating, or deleting child objects based on the incoming request."