API_BASE_URL = ''  # Empty string for same-origin requests
JWT_SECRET_KEY = 'jwt-secret-key'

class APIEndpoints:
    LOGIN = '/api/auth/login'
    REGISTER = '/api/auth/register'
    SNIPPETS = '/api/snippets'
    
    @staticmethod
    def SNIPPET(id: str):
        return f'/api/snippets/{id}'