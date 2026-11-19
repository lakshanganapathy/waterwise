"""Supabase database connection for WaterWise."""

import streamlit as st
from supabase import Client, create_client


def get_supabase_client() -> Client:
    """Return a Supabase client isolated to this Streamlit session.

    Supabase clients hold mutable authentication state. Caching a single
    client with ``st.cache_resource`` would share that state across users.
    """

    client_key = "_waterwise_supabase_client"
    if client_key not in st.session_state:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        st.session_state[client_key] = create_client(url, key)

    return st.session_state[client_key]
