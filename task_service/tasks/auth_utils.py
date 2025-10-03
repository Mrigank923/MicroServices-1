from rest_framework_simplejwt.authentication import JWTAuthentication

def validate_service_token(token):
    authenticator = JWTAuthentication()
    try:
        validated_token = authenticator.get_validated_token(token)
        return validated_token.get("service") == "order_service"
    except:
        return False
