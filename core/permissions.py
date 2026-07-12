"""Role-based access control helpers."""



class Role:
    """User role constants."""
    STUDENT = "student"
    FACULTY = "faculty"
    ADMIN = "admin"
    SUPER_ADMIN = "super_admin"


def has_permission(user_role: str, required_role: str) -> bool:
    """Check if a user role meets the required role."""
    role_hierarchy = {
        Role.STUDENT: 1,
        Role.FACULTY: 2,
        Role.ADMIN: 3,
        Role.SUPER_ADMIN: 4,
    }
    return role_hierarchy.get(user_role, 0) >= role_hierarchy.get(required_role, 0)
