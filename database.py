import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client, Client

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_PUBLISHABLE_KEY")

if not supabase_url:
    raise ValueError("SUPABASE_URL is missing")

if not supabase_key:
    raise ValueError("SUPABASE_PUBLISHABLE_KEY is missing")

supabase: Client = create_client(supabase_url, supabase_key)