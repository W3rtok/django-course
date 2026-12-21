from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-input", "placeholder": "Заголовок записи"}
            ),
            "content": forms.Textarea(
                attrs={"class": "form-textarea", "rows": 8, "placeholder": "Текст"}
            ),
        }
        labels = {
            "title": "Заголовок",
            "content": "Текст",
        }

    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title.strip()) < 5:
            raise forms.ValidationError("Заголовок должен быть не короче 5 символов.")
        return title.strip()