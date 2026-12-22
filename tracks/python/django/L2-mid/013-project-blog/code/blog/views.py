from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from blog.forms import CommentForm, PostForm
from blog.models import Post


class PostList(ListView):
    paginate_by = 5

    def get_queryset(self):
        return Post.objects.published().for_list()


class PostDetail(DetailView):
    def get_queryset(self):
        return Post.objects.visible_to(self.request.user).select_related("author")

    def get_context_data(self, **kwargs):
        comments = self.object.comments.select_related("author")
        return super().get_context_data(comments=comments, form=CommentForm(), **kwargs)


class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdate(LoginRequiredMixin, UpdateView):
    form_class = PostForm

    def get_queryset(self):
        return self.request.user.posts.all()


@login_required
@require_POST
def add_comment(request: HttpRequest, pk: int) -> HttpResponse:
    post = get_object_or_404(Post.objects.published(), pk=pk)
    form = CommentForm(request.POST)
    if not form.is_valid():
        context = {"post": post, "form": form, "comments": post.comments.select_related("author")}
        return render(request, "blog/post_detail.html", context, status=422)
    form.instance.post = post
    form.instance.author = request.user
    form.save()
    return redirect(post)
