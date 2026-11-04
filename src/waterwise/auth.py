"""Authentication helpers for WaterWise."""

from typing import Any

from waterwise.database import get_supabase_client


def sign_up(
    email: str,
    password: str,
) -> Any:
    """Create a new WaterWise user account."""

    if not email.strip():
        raise ValueError("Email is required.")

    if len(password) < 8:
        raise ValueError(
            "Password must contain at least 8 characters."
        )

    supabase = get_supabase_client()

    response = supabase.auth.sign_up(
        {
            "email": email.strip(),
            "password": password,
        }
    )

    return response


def sign_in(
    email: str,
    password: str,
) -> Any:
    """Sign in an existing WaterWise user."""

    if not email.strip():
        raise ValueError("Email is required.")

    if not password:
        raise ValueError("Password is required.")

    supabase = get_supabase_client()

    response = supabase.auth.sign_in_with_password(
        {
            "email": email.strip(),
            "password": password,
        }
    )

    return response


def sign_out() -> None:
    """Sign out the current WaterWise user."""

    supabase = get_supabase_client()
    supabase.auth.sign_out()


def get_current_user() -> Any | None:
    """Return the currently authenticated user."""

    supabase = get_supabase_client()

    response = supabase.auth.get_user()

    if response is None:
        return None

    return response.user


def get_current_user_id() -> str | None:
    """Return the authenticated user's UUID."""

    try:
        user = get_current_user()
    except Exception:
        return None

    if user is None:
        return None

    return str(user.id)



def reset_password_request(
    email: str,
) -> None:
    """Send a password-reset email to a WaterWise user."""

    if not email.strip():
        raise ValueError("Email is required.")

    supabase = get_supabase_client()

    supabase.auth.reset_password_email(
        email.strip(),
        options={
            "redirect_to": "https://waterwise-decision-support.streamlit.app",
        },
    )