"""Request-scoped "who's logged in, if anyone" — set once per request by the
get_current_user_optional dependency (app/auth/dependencies.py) on routes
that opt in (solve/notes/tutor), and read deep inside app/providers/factory.py
to prefer a logged-in student's own saved Gemini key over the local-file/
`.env` fallback. A contextvar avoids threading a `user` parameter through
every service function between the route and the provider factory.
"""
from contextvars import ContextVar
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from app.db.models import User

current_user_var: ContextVar[Optional["User"]] = ContextVar("current_user", default=None)
