from collections.abc import Callable

Profile = dict[str, str]
Loader = Callable[[str, str], Profile]


def load_profile(tenant_id: str, user_id: str, loader: Loader) -> Profile:
    return loader(tenant_id, user_id)
