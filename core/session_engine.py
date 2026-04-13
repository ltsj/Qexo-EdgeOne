def get_session_engine(is_serverless):
    if is_serverless:
        return 'django.contrib.sessions.backends.signed_cookies'
    return 'django.contrib.sessions.backends.db'
