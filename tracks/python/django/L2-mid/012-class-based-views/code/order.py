import setup_demo  # noqa: F401
from recipes.views import RecipeUpdate

print(" -> ".join(cls.__name__ for cls in RecipeUpdate.__mro__[:8]))
