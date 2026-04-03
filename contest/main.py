def array_diff(a: list, b: list) -> list:
    result = []
    for item in a:
        if item not in b:
            result.append(item)
    return result


def sum_pairs(nums: list, sum: int) -> list:
    seen = set()
    for i in range(len(nums)):
        need = sum - nums[i]
        if need in seen:
            return [need, nums[i]]
        seen.add(nums[i])
    return None


def remove_duplicate_ids(obj: dict) -> dict:
    keys = list(obj.keys())
    keys.sort(key=lambda k: int(k), reverse=True)

    claimed = set()
    result = {}

    for key in keys:
        chars = []
        for ch in obj[key]:
            if ch not in chars and ch not in claimed:
                chars.append(ch)
                claimed.add(ch)
        result[key] = chars

    return result


def lazy(n):
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            count += 1
            if n > 0:
                if (count - 1) % n == 0:
                    return func(*args, **kwargs)
                else:
                    return None
            else:
                if count % (-n) == 0:
                    return None
                else:
                    return func(*args, **kwargs)
        return wrapper
    return decorator
