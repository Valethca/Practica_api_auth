from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt

def rol_requerido(*roles_permitidos):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            rol_usuario = claims.get("rol")
            if rol_usuario not in roles_permitidos:
                return jsonify({"error": "Acceso denegado: permisos insuficientes"}), 403
            return fn(*args, **kwargs)
        return decorator
    return wrapper