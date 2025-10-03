from rest_framework_simplejwt.tokens import AccessToken

def generate_service_token():
    token = AccessToken()
    token['service'] = 'task_service'
    return str(token)
