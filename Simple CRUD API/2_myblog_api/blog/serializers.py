# from rest_framework import serializers
# from .models import Post, Comment

# # A simple serializer for the Comment model
# class CommentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Comment
#         fields = ['id', 'author', 'text', 'created_at']

# # The nested serializer for the Post model
# class PostSerializer(serializers.ModelSerializer):
#     comments = CommentSerializer(many=True, read_only=True)

#     class Meta:
#         model = Post
#         fields = ['id', 'title', 'content', 'created_at', 'comments']


# blog/serializers.py

from rest_framework import serializers
from .models import Post, Comment

# The CommentSerializer needs to be defined first
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author', 'text', 'created_at']
        read_only_fields = ['id', 'created_at']

# The PostSerializer with the overridden update method
class PostSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, required=False) # 'comments' field is writable now

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'created_at', 'comments']
        read_only_fields = ['id', 'created_at']

    # Override the update method to handle nested updates
    def update(self, instance, validated_data):
        comments_data = validated_data.pop('comments', None)

        # Update Post fields
        instance.title = validated_data.get('title', instance.title)
        instance.content = validated_data.get('content', instance.content)
        instance.save()

        # Update/Create Comments
        if comments_data is not None:
            # First, delete any existing comments
            instance.comments.all().delete()
            
            # Then, create new comments from the request data
            for comment_data in comments_data:
                Comment.objects.create(post=instance, **comment_data)

        return instance

class CommentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['author', 'text', 'post']