from collections.abc import Callable

Profile = dict[str, str]
Loader = Callable[[str, str], Profile]
Cache = dict[str, Profile]


def load_profile(cache: Cache, tenant_id: str, user_id: str, loader: Loader) -> Profile:
    key = f"profile:{tenant_id}:{user_id}"
    if key not in cache:
        cache[key] = loader(tenant_id, user_id)
    return cache[key]
